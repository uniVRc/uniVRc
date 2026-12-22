"""uniVRc Syntax Analyzer / Diagnostics & Parse Tree Server for VS Code.

Self-contained ANTLR4 diagnostics and parse-tree JSON exporter for uniVRc (.vr) files.
"""

import argparse
import json
import os
import sys

# Ensure UTF-8 stdin/stdout on both Windows and Linux/WSL
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

_PUNCT_TOKENS = {
    "SEMI", "COMMA", "LPAREN", "RPAREN",
    "LBRACE", "RBRACE", "LBRACK", "RBRACK", "COLON",
}


def _load_antlr():
    from antlr4 import CommonTokenStream, InputStream
    from antlr4.error.ErrorListener import ErrorListener
    from antlr4.tree.Tree import ErrorNodeImpl, TerminalNodeImpl
    from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcLexer import PseudoSynthUniVRcLexer
    from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcParser import PseudoSynthUniVRcParser
    return (
        CommonTokenStream,
        InputStream,
        ErrorListener,
        ErrorNodeImpl,
        TerminalNodeImpl,
        PseudoSynthUniVRcLexer,
        PseudoSynthUniVRcParser,
    )


def _run_parse(source_code: str):
    (
        CommonTokenStream,
        InputStream,
        ErrorListener,
        ErrorNodeImpl,
        TerminalNodeImpl,
        PseudoSynthUniVRcLexer,
        PseudoSynthUniVRcParser,
    ) = _load_antlr()

    class DiagnosticListener(ErrorListener):
        def __init__(self, phase: str):
            super().__init__()
            self.phase = phase
            self.errors = []

        def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
            length = len(offendingSymbol.text) if offendingSymbol and offendingSymbol.text else 1
            self.errors.append(
                {
                    "line": line,
                    "column": column + 1,
                    "endLine": line,
                    "endColumn": column + 1 + length,
                    "message": f"[uniVRc] {self.phase} Error: {msg}",
                    "severity": "error",
                }
            )

    input_stream = InputStream(source_code)
    lexer = PseudoSynthUniVRcLexer(input_stream)
    lexer_listener = DiagnosticListener("Lexer")
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexer_listener)

    token_stream = CommonTokenStream(lexer)
    parser = PseudoSynthUniVRcParser(token_stream)
    parser_listener = DiagnosticListener("Syntax")
    parser.removeErrorListeners()
    parser.addErrorListener(parser_listener)

    tree = parser.program()
    diagnostics = lexer_listener.errors + parser_listener.errors
    return tree, parser, diagnostics, ErrorNodeImpl, TerminalNodeImpl


def analyze_code(source_code: str):
    """Analyze uniVRc source code using ANTLR4 and return diagnostics."""
    if not source_code.strip():
        return []

    try:
        _, _, diagnostics, _, _ = _run_parse(source_code)
        return diagnostics
    except ImportError as err:
        return [
            {
                "line": 1,
                "column": 1,
                "endLine": 1,
                "endColumn": 1,
                "message": f"ANTLR4 dependency import error: {err}",
                "severity": "warning",
            }
        ]
    except Exception as e:
        return [
            {
                "line": 1,
                "column": 1,
                "endLine": 1,
                "endColumn": 1,
                "message": f"[uniVRc] Parse Error: {e}",
                "severity": "error",
            }
        ]


def _rule_summary(ctx, base_name: str) -> str:
    """Return a concise human-readable label hint for structural rules."""
    try:
        if base_name == "moduleDef" and ctx.ID():
            return ctx.ID().getText()
        if base_name == "portDecl" and ctx.ID():
            direction = ctx.portDir().getText() if ctx.portDir() else ""
            return f"{direction} {ctx.ID().getText()}".strip()
        if base_name == "varDecl" and ctx.ID():
            return ctx.ID().getText()
        if base_name == "scalarLvalue" and ctx.ID():
            return ctx.ID().getText()
        if base_name == "forStmt" and hasattr(ctx, "ID") and ctx.ID():
            s = ctx.numLit(0).getText() if ctx.numLit(0) else ""
            e = ctx.numLit(1).getText() if ctx.numLit(1) else ""
            return f"{ctx.ID().getText()} in ({s}, {e})"
        if base_name == "typeDesc":
            return ctx.getText()
    except Exception:
        pass
    return ""


def _alt_label(ctx, base_name: str) -> str:
    """Extract ANTLR labeled alternative name when it differs from base rule."""
    cls_name = type(ctx).__name__
    if cls_name.endswith("Context"):
        cls_name = cls_name[:-7]
    if not cls_name:
        return ""
    lowered = cls_name[0].lower() + cls_name[1:]
    if lowered == base_name:
        return ""
    return cls_name


def build_parse_tree_json(source_code: str):
    """Parse uniVRc source code and return a JSON-serializable parse tree + stats."""
    if not source_code.strip():
        return {
            "tree": None,
            "diagnostics": [],
            "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 0},
        }

    try:
        root_ctx, parser, diagnostics, ErrorNodeImpl, TerminalNodeImpl = _run_parse(source_code)
    except Exception as err:
        return {
            "tree": None,
            "diagnostics": [
                {
                    "line": 1,
                    "column": 1,
                    "endLine": 1,
                    "endColumn": 1,
                    "message": f"[uniVRc] Parse Error: {err}",
                    "severity": "error",
                }
            ],
            "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 1},
        }

    rule_names = parser.ruleNames
    sym_names = parser.symbolicNames
    next_id = 0
    stats = {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 0}

    def token_name(ttype: int) -> str:
        if ttype == -1:
            return "EOF"
        if 0 <= ttype < len(sym_names) and sym_names[ttype]:
            return sym_names[ttype]
        return f"TOKEN_{ttype}"

    def convert(node, depth: int):
        nonlocal next_id
        nid = next_id
        next_id += 1
        if depth > stats["depth"]:
            stats["depth"] = depth

        if isinstance(node, ErrorNodeImpl):
            tok = node.getSymbol()
            text = tok.text if tok and tok.text is not None else "<error>"
            line = tok.line if tok else 1
            col = (tok.column + 1) if tok else 1
            stats["errors"] += 1
            return {
                "id": nid,
                "kind": "error",
                "name": "ERROR",
                "text": text,
                "summary": "",
                "alt": "",
                "isPunct": False,
                "line": line,
                "column": col,
                "endLine": line,
                "endColumn": col + max(1, len(text)),
                "descendants": 0,
                "children": [],
            }

        if isinstance(node, TerminalNodeImpl):
            tok = node.getSymbol()
            ttype = tok.type if tok else -1
            tname = token_name(ttype)
            text = tok.text if tok and tok.text is not None else ""
            line = tok.line if tok else 1
            col = (tok.column + 1) if tok else 1
            stats["tokens"] += 1
            return {
                "id": nid,
                "kind": "token",
                "name": tname,
                "text": text,
                "summary": "",
                "alt": "",
                "isPunct": tname in _PUNCT_TOKENS,
                "line": line,
                "column": col,
                "endLine": line,
                "endColumn": col + max(1, len(text)),
                "descendants": 0,
                "children": [],
            }

        rule_idx = node.getRuleIndex()
        base_name = rule_names[rule_idx] if 0 <= rule_idx < len(rule_names) else type(node).__name__
        alt = _alt_label(node, base_name)
        summary = _rule_summary(node, base_name)
        stats["rules"] += 1
        if base_name == "moduleDef":
            stats["modules"] += 1

        start_tok = getattr(node, "start", None)
        stop_tok = getattr(node, "stop", None) or start_tok
        s_line = start_tok.line if start_tok else 1
        s_col = (start_tok.column + 1) if start_tok else 1
        e_line = stop_tok.line if stop_tok else s_line
        stop_len = len(stop_tok.text) if (stop_tok and stop_tok.text) else 1
        e_col = (stop_tok.column + 1 + stop_len) if stop_tok else s_col + 1

        children = []
        desc = 0
        count = node.getChildCount()
        for i in range(count):
            child = convert(node.getChild(i), depth + 1)
            children.append(child)
            desc += 1 + child["descendants"]

        return {
            "id": nid,
            "kind": "rule",
            "name": base_name,
            "text": "",
            "summary": summary,
            "alt": alt,
            "isPunct": False,
            "line": s_line,
            "column": s_col,
            "endLine": e_line,
            "endColumn": e_col,
            "descendants": desc,
            "children": children,
        }

    tree_json = convert(root_ctx, 0)
    return {
        "tree": tree_json,
        "diagnostics": diagnostics,
        "stats": stats,
    }


def main():
    parser = argparse.ArgumentParser(description="uniVRc Syntax Analyzer")
    parser.add_argument("--file", help="Path to .vr file to analyze")
    parser.add_argument("--stdin", action="store_true", help="Read source code from standard input")
    parser.add_argument("--tree", action="store_true", help="Output ANTLR4 parse tree as JSON")
    args = parser.parse_args()

    source = ""
    if args.stdin:
        source = sys.stdin.read()
    elif args.file:
        if os.path.exists(args.file):
            with open(args.file, "r", encoding="utf-8") as f:
                source = f.read()
        else:
            err = [
                {
                    "line": 1,
                    "column": 1,
                    "endLine": 1,
                    "endColumn": 1,
                    "message": f"File not found: {args.file}",
                    "severity": "error",
                }
            ]
            if args.tree:
                print(json.dumps({"tree": None, "diagnostics": err, "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 1}}))
            else:
                print(json.dumps(err))
            return
    elif not sys.stdin.isatty():
        source = sys.stdin.read()

    if args.tree:
        print(json.dumps(build_parse_tree_json(source)))
    else:
        print(json.dumps(analyze_code(source)))


if __name__ == "__main__":
    main()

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
    if not diagnostics:
        try:
            from semantic import analyze_semantics
            diagnostics.extend(analyze_semantics(tree, PseudoSynthUniVRcParser))
        except Exception as sem_err:
            diagnostics.append(
                {
                    "line": 1,
                    "column": 1,
                    "endLine": 1,
                    "endColumn": 1,
                    "message": f"[uniVRc] Semantic Analyzer Error: {sem_err}",
                    "severity": "warning",
                }
            )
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


def _build_ast_tree_json(source_code: str):
    """Parse uniVRc source code and return a compact typed AST as tree JSON."""
    if not source_code.strip():
        return {
            "tree": None,
            "diagnostics": [],
            "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 0},
        }

    try:
        root_ctx, parser, diagnostics, _, _ = _run_parse(source_code)
        from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcParser import PseudoSynthUniVRcParser
        from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcVisitor import PseudoSynthUniVRcVisitor
    except Exception as err:
        return {
            "tree": None,
            "diagnostics": [
                {
                    "line": 1,
                    "column": 1,
                    "endLine": 1,
                    "endColumn": 1,
                    "message": f"[uniVRc] AST Error: {err}",
                    "severity": "error",
                }
            ],
            "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 1},
        }

    next_id = 0

    def span_of(ctx):
        st = getattr(ctx, "start", None)
        sp = getattr(ctx, "stop", None) or st
        sl = st.line if st else 1
        sc = (st.column + 1) if st else 1
        el = sp.line if sp else sl
        slen = len(sp.text) if (sp and sp.text) else 1
        ec = (sp.column + 1 + slen) if sp else sc + 1
        return sl, sc, el, ec

    def make_node(kind, name, ctx=None, *, text="", summary="", alt="", children=None):
        nonlocal next_id
        nid = next_id
        next_id += 1
        ch = [c for c in (children or []) if c is not None]
        desc = sum(1 + c["descendants"] for c in ch)
        sl, sc, el, ec = span_of(ctx) if ctx is not None else (1, 1, 1, 2)
        return {
            "id": nid,
            "kind": kind,
            "name": name,
            "text": text,
            "summary": summary,
            "alt": alt,
            "isPunct": False,
            "line": sl,
            "column": sc,
            "endLine": el,
            "endColumn": ec,
            "descendants": desc,
            "children": ch,
        }

    class AstBuilder(PseudoSynthUniVRcVisitor):
        def _stmts(self, stmt_ctxs):
            out = []
            for sc in stmt_ctxs:
                nd = self.visit(sc)
                if nd is not None:
                    out.append(nd)
            return out

        def visitProgram(self, ctx):
            mods = [self.visit(m) for m in ctx.moduleDef()]
            return make_node("rule", "Program", ctx, summary=f"{len(mods)} module(s)", children=mods)

        def visitModuleDef(self, ctx):
            mname = ctx.ID().getText() if ctx.ID() else "<unnamed>"
            ports = self.visit(ctx.portList()) if ctx.portList() else []
            body = self._stmts(ctx.statement())
            ports_node = make_node("rule", "Ports", ctx, summary=f"{len(ports)} port(s)", children=ports)
            body_node = make_node("rule", "Body", ctx, summary=f"{len(body)} stmt(s)", children=body)
            return make_node("rule", "moduleDef", ctx, summary=mname, children=[ports_node, body_node])

        def visitPortList(self, ctx):
            return [self.visit(p) for p in ctx.portDecl()]

        def visitPortDecl(self, ctx):
            direction = ctx.portDir().getText() if ctx.portDir() else ""
            t_str = ctx.typeDesc().getText() if ctx.typeDesc() else "untyped"
            pname = ctx.ID().getText() if ctx.ID() else "?"
            arr = ctx.arrayDim().getText() if ctx.arrayDim() else ""
            return make_node("rule", "portDecl", ctx, summary=f"{direction} {t_str} {pname}{arr}".strip())

        def visitStatement(self, ctx):
            for rule in (ctx.varDecl, ctx.assignStmt, ctx.augAssignStmt, ctx.incDecStmt,
                         ctx.ifStmt, ctx.switchStmt, ctx.forStmt, ctx.whileStmt):
                sub = rule()
                if sub:
                    return self.visit(sub)
            return None

        def visitVarDecl(self, ctx):
            t_str = ctx.typeDesc().getText() if ctx.typeDesc() else ""
            vname = ctx.ID().getText() if ctx.ID() else "?"
            arr = ctx.arrayDim().getText() if ctx.arrayDim() else ""
            ch = [self.visit(ctx.expr())] if ctx.expr() else []
            return make_node("rule", "varDecl", ctx, summary=f"{t_str} {vname}{arr}".strip(), children=ch)

        def visitScalarLvalue(self, ctx):
            name = ctx.ID().getText() if ctx.ID() else "?"
            idxs = ctx.indexExpr()
            if not idxs:
                return make_node("token", "ScalarLValue", ctx, text=name)
            if len(idxs) == 1:
                return make_node("rule", "IndexLValue", ctx, summary=name, children=[self.visit(idxs[0])])
            return make_node("rule", "SliceLValue", ctx, summary=name, children=[self.visit(idxs[0]), self.visit(idxs[1])])

        def visitLvalue(self, ctx):
            if ctx.scalarLvalue():
                return self.visit(ctx.scalarLvalue())
            return make_node("rule", "ConcatLValue", ctx, children=[self.visit(lv) for lv in ctx.lvalueList().lvalue()])

        def visitAssignStmt(self, ctx):
            return make_node("rule", "assignStmt", ctx, summary="=", children=[self.visit(ctx.lvalue()), self.visit(ctx.expr())])

        def visitAugAssignStmt(self, ctx):
            return make_node("rule", "augAssignStmt", ctx, summary=ctx.AUGOP().getText(), children=[self.visit(ctx.scalarLvalue()), self.visit(ctx.expr())])

        def visitIncDecStmt(self, ctx):
            return make_node("rule", "incDecStmt", ctx, summary=ctx.INCOP().getText(), children=[self.visit(ctx.scalarLvalue())])

        def visitIfStmt(self, ctx):
            exprs = [self.visit(e) for e in ctx.expr()]
            blocks = []
            cur = None
            for child in ctx.children:
                txt = child.getText()
                if txt == "{":
                    cur = []
                elif txt == "}":
                    blocks.append(cur)
                    cur = None
                elif cur is not None and isinstance(child, PseudoSynthUniVRcParser.StatementContext):
                    nd = self.visit(child)
                    if nd is not None:
                        cur.append(nd)
            children = []
            if exprs:
                children.append(make_node("rule", "Cond", ctx.expr(0), children=[exprs[0]]))
            if blocks:
                children.append(make_node("rule", "Then", ctx, summary=f"{len(blocks[0])} stmt(s)", children=blocks[0]))
            elif_count = len(ctx.ELIF())
            for i in range(elif_count):
                ec_ch = []
                if 1 + i < len(exprs):
                    ec_ch.append(exprs[1 + i])
                if 1 + i < len(blocks):
                    ec_ch.extend(blocks[1 + i])
                children.append(make_node("rule", f"Elif", ctx, summary=f"#{i}", children=ec_ch))
            if ctx.ELSE() and (1 + elif_count) < len(blocks):
                eb = blocks[1 + elif_count]
                children.append(make_node("rule", "Else", ctx, summary=f"{len(eb)} stmt(s)", children=eb))
            return make_node("rule", "ifStmt", ctx, children=children)

        def visitSwitchStmt(self, ctx):
            ch = [self.visit(ctx.expr())]
            ch.extend(self.visit(c) for c in ctx.caseClause())
            if ctx.defaultClause():
                ch.append(self.visit(ctx.defaultClause()))
            return make_node("rule", "switchStmt", ctx, children=ch)

        def visitCaseClause(self, ctx):
            vals = [self.visit(e) for e in ctx.exprList().expr()]
            body = self._stmts(ctx.statement())
            return make_node("rule", "caseClause", ctx, summary=f"{len(vals)} val(s)", children=vals + body)

        def visitDefaultClause(self, ctx):
            body = self._stmts(ctx.statement())
            return make_node("rule", "defaultClause", ctx, children=body)

        def visitForRangeStmt(self, ctx):
            v = ctx.ID().getText() if ctx.ID() else "i"
            s = ctx.numLit(0).getText() if ctx.numLit(0) else "0"
            e = ctx.numLit(1).getText() if ctx.numLit(1) else "0"
            return make_node("rule", "forStmt", ctx, alt="ForRange", summary=f"{v} in ({s}, {e})", children=self._stmts(ctx.statement()))

        def visitForCStyleStmt(self, ctx):
            ch = []
            if ctx.forInit():
                ch.append(self.visit(ctx.forInit()))
            if ctx.expr():
                ch.append(self.visit(ctx.expr()))
            if ctx.forStep():
                ch.append(self.visit(ctx.forStep()))
            ch.extend(self._stmts(ctx.statement()))
            return make_node("rule", "forStmt", ctx, alt="ForCStyle", children=ch)

        def visitForInit(self, ctx):
            return self.visit(ctx.varDecl() if ctx.varDecl() else ctx.assignStmt())

        def visitForStep(self, ctx):
            if ctx.incDecStmt():
                return self.visit(ctx.incDecStmt())
            if ctx.augAssignStmt():
                return self.visit(ctx.augAssignStmt())
            return self.visit(ctx.assignStmt())

        def visitWhileStmt(self, ctx):
            return make_node("rule", "whileStmt", ctx, children=[self.visit(ctx.expr())] + self._stmts(ctx.statement()))

        def visitUnaryExpr(self, ctx):
            return make_node("rule", "UnaryOp", ctx, summary=ctx.getChild(0).getText(), children=[self.visit(ctx.expr())])

        def _bin(self, ctx):
            return make_node("rule", "BinaryOp", ctx, summary=ctx.getChild(1).getText(), children=[self.visit(ctx.getChild(0)), self.visit(ctx.getChild(2))])

        visitMulExpr = _bin
        visitAddExpr = _bin
        visitShiftExpr = _bin
        visitRelExpr = _bin
        visitEqExpr = _bin
        visitBitAndExpr = _bin
        visitBitXorExpr = _bin
        visitBitOrExpr = _bin
        visitLogicAndExpr = _bin
        visitLogicOrExpr = _bin
        visitIdxMulExpr = _bin
        visitIdxAddExpr = _bin
        visitIdxShiftExpr = _bin

        def visitTernaryExpr(self, ctx):
            return make_node("rule", "TernaryOp", ctx, summary="?:", children=[self.visit(ctx.expr(0)), self.visit(ctx.expr(1)), self.visit(ctx.expr(2))])

        def visitPostfixExprRule(self, ctx): return self.visit(ctx.postfixExpr())
        def visitIdxParenExpr(self, ctx): return self.visit(ctx.indexExpr())
        def visitIdxPostfixExpr(self, ctx): return self.visit(ctx.postfixExpr())
        def visitAtomExpr(self, ctx): return self.visit(ctx.atom())
        def visitConcatExprRule(self, ctx): return self.visit(ctx.concatExpr())
        def visitBuiltinExpr(self, ctx): return self.visit(ctx.builtinCall())
        def visitParenExpr(self, ctx): return self.visit(ctx.expr())

        def visitArrayElemSliceExpr(self, ctx):
            return make_node("rule", "ArrayElemSlice", ctx, children=[self.visit(ctx.atom()), self.visit(ctx.indexExpr(0)), self.visit(ctx.indexExpr(1)), self.visit(ctx.indexExpr(2))])

        def visitSliceExpr(self, ctx):
            return make_node("rule", "SliceExpr", ctx, summary="hi:lo", children=[self.visit(ctx.atom()), self.visit(ctx.indexExpr(0)), self.visit(ctx.indexExpr(1))])

        def visitArrayIndexExpr(self, ctx):
            return make_node("rule", "IndexExpr", ctx, summary="[]", children=[self.visit(ctx.atom()), self.visit(ctx.indexExpr())])

        def visitBoolLitExpr(self, ctx):
            return make_node("token", "BoolLit", ctx, text=ctx.getText())

        def visitIdExpr(self, ctx):
            return make_node("token", "Identifier", ctx, text=ctx.ID().getText())

        def visitNumExpr(self, ctx):
            return make_node("token", "NumberLit", ctx, text=ctx.numLit().getText())

        def visitConcatList(self, ctx):
            return make_node("rule", "Concat", ctx, summary="${...}", children=[self.visit(e) for e in ctx.exprList().expr()])

        def visitConcatRep(self, ctx):
            cnt_txt = ctx.POS_INT().getText() if ctx.POS_INT() else ctx.ID().getText()
            return make_node("rule", "Replication", ctx, summary=f"{cnt_txt}{{}}", children=[self.visit(ctx.expr())])

        def visitMinMaxCall(self, ctx):
            return make_node("rule", "BuiltinCall", ctx, summary=ctx.getChild(0).getText(), children=[self.visit(ctx.expr(0)), self.visit(ctx.expr(1))])

        def visitAbsCall(self, ctx):
            return make_node("rule", "BuiltinCall", ctx, summary="abs", children=[self.visit(ctx.expr())])

        def visitErrorNode(self, node):
            tok = node.getSymbol()
            return make_node("error", "ERROR", text=(tok.text if tok and tok.text else "<error>"))

    try:
        ast_tree = AstBuilder().visit(root_ctx)
    except Exception as err:
        return {
            "tree": None,
            "diagnostics": diagnostics + [{
                "line": 1, "column": 1, "endLine": 1, "endColumn": 1,
                "message": f"[uniVRc] AST Error: {err}", "severity": "error",
            }],
            "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 1},
        }

    stats = {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 0}

    def tally(nd, d):
        if nd is None:
            return
        if d > stats["depth"]:
            stats["depth"] = d
        if nd["kind"] == "error":
            stats["errors"] += 1
        elif nd["kind"] == "token":
            stats["tokens"] += 1
        else:
            stats["rules"] += 1
            if nd["name"] == "moduleDef":
                stats["modules"] += 1
        for c in nd["children"]:
            tally(c, d + 1)

    tally(ast_tree, 0)
    return {"tree": ast_tree, "diagnostics": diagnostics, "stats": stats}


def main():
    parser = argparse.ArgumentParser(description="uniVRc Syntax Analyzer")
    parser.add_argument("--file", help="Path to .vr file to analyze")
    parser.add_argument("--stdin", action="store_true", help="Read source code from standard input")
    parser.add_argument("--tree", action="store_true", help="Output ANTLR4 parse tree as JSON")
    parser.add_argument("--ast", action="store_true", help="Output typed uniVRc AST as JSON")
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
            if args.tree or args.ast:
                print(json.dumps({"tree": None, "diagnostics": err, "stats": {"rules": 0, "tokens": 0, "modules": 0, "depth": 0, "errors": 1}}))
            else:
                print(json.dumps(err))
            return
    elif not sys.stdin.isatty():
        source = sys.stdin.read()

    if args.ast:
        print(json.dumps(_build_ast_tree_json(source)))
    elif args.tree:
        print(json.dumps(build_parse_tree_json(source)))
    else:
        print(json.dumps(analyze_code(source)))


if __name__ == "__main__":
    main()

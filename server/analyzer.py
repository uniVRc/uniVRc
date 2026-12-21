"""uniVRc Syntax Analyzer / Diagnostics Server for VS Code.

Self-contained ANTLR4 diagnostics server for uniVRc (.vr) source files.
"""

import argparse
import io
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


def analyze_code(source_code: str):
    """Analyze uniVRc source code using ANTLR4 and return diagnostics."""
    diagnostics = []
    if not source_code.strip():
        return diagnostics

    try:
        from antlr4 import CommonTokenStream, InputStream
        from antlr4.error.ErrorListener import ErrorListener
        from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcLexer import PseudoSynthUniVRcLexer
        from antlr_gen.pseudo_synth_univrc.PseudoSynthUniVRcParser import PseudoSynthUniVRcParser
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

    try:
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

        parser.program()

        diagnostics.extend(lexer_listener.errors)
        diagnostics.extend(parser_listener.errors)
    except Exception as e:
        diagnostics.append(
            {
                "line": 1,
                "column": 1,
                "endLine": 1,
                "endColumn": 1,
                "message": f"[uniVRc] Parse Error: {e}",
                "severity": "error",
            }
        )

    return diagnostics


def main():
    parser = argparse.ArgumentParser(description="uniVRc Syntax Analyzer")
    parser.add_argument("--file", help="Path to .vr file to analyze")
    parser.add_argument("--stdin", action="store_true", help="Read source code from standard input")
    args = parser.parse_args()

    source = ""
    if args.stdin:
        source = sys.stdin.read()
    elif args.file:
        if os.path.exists(args.file):
            with open(args.file, "r", encoding="utf-8") as f:
                source = f.read()
        else:
            print(
                json.dumps(
                    [
                        {
                            "line": 1,
                            "column": 1,
                            "endLine": 1,
                            "endColumn": 1,
                            "message": f"File not found: {args.file}",
                            "severity": "error",
                        }
                    ]
                )
            )
            return
    elif not sys.stdin.isatty():
        source = sys.stdin.read()

    results = analyze_code(source)
    print(json.dumps(results))


if __name__ == "__main__":
    main()

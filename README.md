# uniVRc

<p align="center">
  <img src="https://raw.githubusercontent.com/uniVRc/uniVRc/main/icon.png" width="128" height="128" alt="uniVRc Logo" />
  <br>
  <b>Official VS Code extension for the uniVRc (.vr) Hardware Description Language</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Language-uniVRc-orange.svg" alt="uniVRc" />
  <img src="https://img.shields.io/badge/Parser-ANTLR4-blue.svg" alt="ANTLR4" />
  <img src="https://img.shields.io/badge/VS%20Code-1.60%2B-007ACC.svg" alt="VS Code" />
  <img src="https://img.shields.io/badge/Snippets-13%20Templates-success.svg" alt="Snippets" />
</p>

---

## Supported Language Features

- **Modules & Ports:** Mandatory `@MODULE` header (multiple modules allowed per file). Every port requires `in` or `out` **and an explicit type** (`int`, `bool`, `unsigned`, `signed`); optional 1D array dimension (`name[N]`) is supported.
- **Types & Arrays:** `int`, `bool`, `unsigned` / `unsigned<POS_INT>`, `signed` / `signed<POS_INT>`, and at most **1D** arrays (`type name[POS_INT]`).
- **Literals & Comments:** Positive integers (`POS_INT: [1-9][0-9]*`) for widths, array sizes, and replication counts; non-negative integers (`[0-9]+`); boolean literals (`true`, `false`); comments (`//`, `#`, `/* ... */`).
- **Assignments & Inc/Dec:**
  - Simple assignment (`=`) to identifiers, 1D array elements (`arr[i]`), bit-slices (`x[hi:lo]`), or concatenation targets (`${hi, lo}`).
  - Augmented assignments (`+=`, `-=`) and postfix `x++`/`x--` on scalar/indexed/sliced targets only (statement / `for` step).
- **Non-Negative Indices & 1D Limit:** Negative indices (`a[-1]`, `a[7:-1]`), 2D array declarations, and `a[0][1]` indexing are rejected (`a[i][7:0]` is allowed).
- **Concatenation & Replication:** `${a, b, ...}` and `n{a}`.
- **Control Flow:**
  - `if` / `elif` / `else`
  - `switch (expr) { case (v1, v2) { ... } default { ... } }`
  - Range `for`: `for (i in (0, 8)) { ... }` (numeric literal bounds only)
  - C-style `for`: `for (init; cond; step) { ... }` (supports `varDecl` in `init` and `++`/`--`/augmented ops in `step`)
  - `while (cond) { ... }`
- **Operators (highest to lowest precedence):**
  1. Bit-slice & indexing: `a[hi:lo]`, `a[i]`
  2. Unary: `+`, `-`, `~`, `!`
  3. Arithmetic: `*`, `/`, `%` then `+`, `-`
  4. Shift: `<<`, `>>`
  5. Relational & Equality: `<=`, `>=`, `<`, `>` then `==`, `!=`
  6. Bitwise: `&`, `^`, `|`
  7. Logical: `&&`, `||`
  8. Ternary: `cond ? a : b`
- **Built-ins:** `min(a, b)`, `max(a, b)`, `abs(x)`.
- **Reserved Keywords:** Keywords cannot be used as variable names.

### Example

```univrc
@MODULE
BytePacker(
    in unsigned<8> hi,
    in unsigned<8> lo,
    in unsigned<16> word_in,
    out unsigned<16> packed
) {
    packed = ${hi, lo};
    unsigned<8> upper = word_in[15:8];
    packed[7:0] = upper;

    for (int i = 0; i < 4; i++) {
        packed += 1;
    }
}
```

---

## Extension Features

- **Real-Time ANTLR4 Diagnostics:** Validates `.vr` files on open, edit (400ms debounce), save, and settings change; displays errors with `[uniVRc]` in the `Problems` panel and status in the status bar (`uniVRc: Valid` / `uniVRc: N error(s)`).
- **Semantic Checking (Name & Type Analysis):** Detects duplicate modules/ports/variables, undeclared identifiers, writing to `in` ports, using module names as values, unassigned `out` ports, unused locals, array/scalar & array-size mismatches, out-of-bounds array indices & bit-slices, reversed slices, `bool` vs numeric mismatches, division/modulo by zero, ternary branch mismatches, invalid replication counts, constant width overflow, truncation, and empty `for` ranges.
- **Interactive Parse Tree & AST Visualizers:** 100% offline SVG viewers (accessible from the editor title bar icons, right-click menu, `uniVRc: Show Parse Tree`, or `uniVRc: Show AST`) with **collapsible/expandable nodes** (`+`/`−` badge or double-click), **Fold Modules**, **Expand All / Collapse All**, Top-Down / Left-Right orientation, Curved / Orthogonal edges, punctuation hiding (Parse Tree mode), search with auto-expand, pan & zoom, click-to-jump to source, live refresh on save, and standalone **SVG export**.
- **Syntax Highlighting:** Highlights comments, `@MODULE`, integer & boolean literals, `if`/`elif`/`else`/`switch`/`case`/`default`/`for`/`while`, `in`/`out`, types, built-ins, augmented/logical/bitwise/arithmetic/concat operators, and calls.
- **File Icon Theme:** Dedicated `uniVRc File Icons` theme for `.vr` / `.VR` files.
- **Document Outline (Symbols):** Lists all modules in a file along with their ports and local variable declarations (single-line, multi-line, and 1D arrays).
- **Token-Aware Auto-Formatter (`Shift+Alt+F`):** Indents `{ }` and `( )` blocks, normalizes spacing around tokens, operators (`+=`, `-=`, `&&`, `||`, `=`, etc.), bit-slices (`x[15:8]`), concatenation (`${hi, lo}`, `4{hi}`), `++`/`--`, and types (`signed<16> x`), keeps comments untouched, and preserves blank lines and `CRLF`/`LF` endings.
- **Hover Documentation:** Docs and examples for `@MODULE`, `in`/`out`, `int`/`bool`/`unsigned`/`signed`, `true`/`false`, `=`, `if`/`elif`/`else`/`switch`/`case`/`default`/`for`/`while`, `$`, and `min`/`max`/`abs`.
- **Go to Definition (`F12` / `Ctrl+Click`):** Jumps to port, variable, and module declarations in the active file.
- **Rename Symbol (`F2`):** Safely renames identifiers in the active file (skips keywords and comments).
- **13 Code Snippets:** `mod`, `if`, `elif`, `ifelse`, `switch`, `while`, `for`, `forc`, `concat`, `rep`, `min`, `max`, `abs`.

---

## Cross-Platform Compatibility & Prerequisites

Works on **Windows**, **WSL**, **Linux**, and **macOS**.

1. **Python 3.8+**
   Auto-detected automatically (`python3`/`python` on Linux/WSL/macOS, `python`/`py`/`python3` on Windows). Optionally override via `univrc.pythonPath`.
2. **ANTLR4 Python Runtime (Required for diagnostics)**
   ```bash
   pip install antlr4-python3-runtime
   ```
   On Ubuntu/WSL with externally managed Python (PEP 668):
   ```bash
   pip install --break-system-packages antlr4-python3-runtime
   ```

---

## Commands & Settings

| Command | Description |
| :--- | :--- |
| `uniVRc: Check Syntax of Active File` | Manually re-runs syntax validation on the active `.vr` file |
| `uniVRc: Show Parse Tree` | Opens the interactive offline SVG ANTLR4 Parse Tree visualizer beside the editor |
| `uniVRc: Show AST` | Opens the interactive offline SVG compact typed AST visualizer beside the editor |

| Setting | Default | Description |
| :--- | :--- | :--- |
| `univrc.enableSyntaxAnalysis` | `true` | Enable real-time ANTLR4 syntax analysis for `.vr` files |
| `univrc.pythonPath` | `""` | Optional Python interpreter path (empty = auto-detect) |

const vscode = require('vscode');
const cp = require('child_process');
const path = require('path');
const fs = require('fs');
const { buildParseTreeHtml } = require('./parseTreeView');

let diagnosticCollection;
let statusBarItem;
let debounceTimer;
let cachedPythonCmd = null;
let parseTreePanel = null;
let parseTreeDocUri = null;
let astPanel = null;
let astDocUri = null;

// ============================================================================
// 1. Hover Documentation Knowledge Base (uniVRc)
// ============================================================================
const HOVER_DOCS = {
    '@MODULE': {
        title: '@MODULE — Hardware Module Declaration',
        desc: 'Mandatory prefix that declares a `uniVRc` module with `in`/`out` ports. Multiple modules are allowed per file.',
        example: '@MODULE\nMyDesign(in unsigned<16> a, in unsigned<16> b, out unsigned<16> y) {\n    int s = a + b;\n    y = s;\n}'
    },
    'in': {
        title: 'in — Input Port / Range Keyword',
        desc: 'Declares an input port on a module, or iterates over a constant numeric range in `for (i in (0, 8)) { ... }`.',
        example: 'in unsigned<16> data_in'
    },
    'out': {
        title: 'out — Output Port',
        desc: 'Declares an output port on a module.',
        example: 'out unsigned<16> data_out'
    },
    'int': {
        title: 'int — Integer Type',
        desc: 'Simple integer variable or port type.',
        example: 'int count = 0;'
    },
    'bool': {
        title: 'bool — Boolean Type',
        desc: '1-bit boolean signal or flag.',
        example: 'bool flag = true;'
    },
    'unsigned': {
        title: 'unsigned / unsigned<W> — Unsigned Integer',
        desc: 'Unsigned integer with optional explicit bit-width `W`.',
        example: 'unsigned<16> x;'
    },
    'signed': {
        title: 'signed / signed<W> — Signed Integer',
        desc: 'Signed two\'s complement integer with optional explicit bit-width `W`.',
        example: 'signed<16> delta;'
    },
    '=': {
        title: '= — Assignment',
        desc: 'Assigns an expression to an identifier or indexed array element.',
        example: 'int t1 = a + b;'
    },
    'if': {
        title: 'if / elif / else — Conditional Statement',
        desc: 'Conditional branching block in `uniVRc`.',
        example: 'if (a > b) {\n    y = a;\n} elif (a == b) {\n    y = 0;\n} else {\n    y = b;\n}'
    },
    'elif': {
        title: 'elif — Else-If Branch',
        desc: 'Checks an additional condition when preceding `if`/`elif` branches are false.',
        example: 'if (sel == 0) {\n    y = a;\n} elif (sel == 1) {\n    y = b;\n} else {\n    y = 0;\n}'
    },
    'else': {
        title: 'else — Alternate Branch',
        desc: 'Executes when preceding `if`/`elif` conditions are false.',
        example: 'if (sel) {\n    y = a;\n} else {\n    y = b;\n}'
    },
    'for': {
        title: 'for — Loop Statement',
        desc: 'Supports constant numeric range form (`for (i in (0, 8)) { ... }`) and C-style form (`for (int i = 0; i < N; i++) { ... }`).',
        example: 'for (i in (0, 4)) {\n    acc += arr[i];\n}'
    },
    'while': {
        title: 'while — Conditional Loop',
        desc: 'Repeats the block while the condition evaluates to true.',
        example: 'while (k < n) {\n    acc += a;\n    k++;\n}'
    },
    'switch': {
        title: 'switch / case / default — Multi-way Branch',
        desc: 'Selects a matching `case (val, ...)` block or optional `default` block.',
        example: 'switch (op) {\n    case (0) {\n        y = a + b;\n    }\n    case (1, 2) {\n        y = a - b;\n    }\n    default {\n        y = 0;\n    }\n}'
    },
    'case': {
        title: 'case — Switch Branch',
        desc: 'Matches one or more values inside a `switch` statement.',
        example: 'case (1, 2) {\n    y = a - b;\n}'
    },
    'default': {
        title: 'default — Default Switch Branch',
        desc: 'Executes when no `case` matches in a `switch` statement.',
        example: 'default {\n    y = 0;\n}'
    },
    '$': {
        title: '${...} / n{a} — Concatenation & Replication',
        desc: 'Concatenates bit vectors `${a, b, ...}` or replicates a value `n{a}`.',
        example: 'packed = ${hi, lo};\nmask = 4{hi};'
    },
    'true': {
        title: 'true — Boolean Literal',
        desc: 'Boolean true constant.',
        example: 'bool enable = true;'
    },
    'false': {
        title: 'false — Boolean Literal',
        desc: 'Boolean false constant.',
        example: 'bool enable = false;'
    },
    'min': {
        title: 'min(a, b) — Minimum',
        desc: 'Returns the smaller of two expressions.',
        example: 'int m = min(a, b);'
    },
    'max': {
        title: 'max(a, b) — Maximum',
        desc: 'Returns the larger of two expressions.',
        example: 'int m = max(a, b);'
    },
    'abs': {
        title: 'abs(x) — Absolute Value',
        desc: 'Returns the absolute value of an expression.',
        example: 'int mag = abs(diff);'
    }
};

const RESERVED_KEYWORDS = new Set([
    'if', 'elif', 'else', 'switch', 'case', 'default', 'for', 'while',
    'in', 'out', 'int', 'bool', 'unsigned', 'signed',
    'true', 'false', 'min', 'max', 'abs'
]);

// ============================================================================
// 2. Cross-Platform Helpers (Windows + Linux/WSL + macOS)
// ============================================================================
function getPythonCandidates(config) {
    const configured = (config.get('pythonPath', '') || '').trim();
    const defaults = process.platform === 'win32'
        ? ['python', 'py', 'python3']
        : ['python3', 'python'];

    const list = [];
    if (configured) {
        list.push(configured);
    }
    if (cachedPythonCmd && !list.includes(cachedPythonCmd)) {
        list.push(cachedPythonCmd);
    }
    for (const cmd of defaults) {
        if (!list.includes(cmd)) {
            list.push(cmd);
        }
    }
    return list;
}

/**
 * Replaces comments with spaces while keeping exact character offsets & newlines.
 */
function maskComments(text) {
    return text.replace(/\/\*[\s\S]*?\*\/|\/\/[^\r\n]*|#[^\r\n]*/g, match =>
        match.replace(/[^\r\n]/g, ' ')
    );
}

/**
 * Finds the index of the matching closing brace '}' starting from an opening '{'.
 */
function findMatchingBrace(text, openIndex) {
    let depth = 0;
    for (let i = openIndex; i < text.length; i++) {
        if (text[i] === '{') {
            depth++;
        } else if (text[i] === '}') {
            depth--;
            if (depth === 0) {
                return i;
            }
        }
    }
    return text.length;
}

/**
 * Extracts DocumentSymbol tree for modules, their ports, and local variables.
 * Works across both single-line and multi-line declarations and CRLF/LF line endings.
 */
function extractDocumentSymbols(document) {
    const text = document.getText();
    const masked = maskComments(text);
    const symbols = [];
    const moduleRanges = [];

    const moduleRegex = /@MODULE\s+([A-Za-z_]\w*)\s*\(([^)]*)\)\s*\{/gi;
    let modMatch;
    while ((modMatch = moduleRegex.exec(masked)) !== null) {
        const name = modMatch[1];
        if (RESERVED_KEYWORDS.has(name.toLowerCase())) {
            continue;
        }

        const headerStart = modMatch.index;
        const prefixMatch = modMatch[0].match(/^@MODULE\s+/i);
        const searchFrom = prefixMatch ? prefixMatch[0].length : 0;
        const nameOffset = modMatch[0].indexOf(name, searchFrom);
        const nameStart = headerStart + Math.max(0, nameOffset);
        const openBraceIdx = headerStart + modMatch[0].length - 1;
        const closeBraceIdx = findMatchingBrace(masked, openBraceIdx);

        const fullRange = new vscode.Range(
            document.positionAt(headerStart),
            document.positionAt(Math.min(text.length, closeBraceIdx + 1))
        );
        const selRange = new vscode.Range(
            document.positionAt(nameStart),
            document.positionAt(nameStart + name.length)
        );

        const modSymbol = new vscode.DocumentSymbol(
            name,
            'Module',
            vscode.SymbolKind.Module,
            fullRange,
            selRange
        );

        // Ports inside (...)
        const portsStr = modMatch[2];
        const portsBaseOffset = headerStart + modMatch[0].indexOf('(') + 1;
        const portRegex = /^(in|out)\s+(?:(?:unsigned|signed)(?:\s*<\s*\d+\s*>)?\s+|(?:int|bool)\s+)?([A-Za-z_]\w*)(?:\s*\[[^\]]*\])?$/;
        let portSegmentStart = 0;
        const segments = portsStr.split(',');
        for (const seg of segments) {
            const trimmedSeg = seg.trim();
            if (trimmedSeg.length > 0) {
                const segIdx = portsBaseOffset + portSegmentStart;
                const leadWs = seg.length - seg.trimStart().length;
                const pm = trimmedSeg.match(portRegex);
                if (pm && !RESERVED_KEYWORDS.has(pm[2])) {
                    const dir = pm[1] || 'port';
                    const pname = pm[2];
                    const pStart = segIdx + leadWs + trimmedSeg.lastIndexOf(pname);
                    const pRange = new vscode.Range(
                        document.positionAt(segIdx + leadWs),
                        document.positionAt(segIdx + leadWs + trimmedSeg.length)
                    );
                    const pSelRange = new vscode.Range(
                        document.positionAt(pStart),
                        document.positionAt(pStart + pname.length)
                    );
                    modSymbol.children.push(
                        new vscode.DocumentSymbol(pname, dir, vscode.SymbolKind.Interface, pRange, pSelRange)
                    );
                }
            }
            portSegmentStart += seg.length + 1;
        }

        // Variable declarations inside { ... }
        const bodyText = masked.slice(openBraceIdx + 1, closeBraceIdx);
        const bodyBaseOffset = openBraceIdx + 1;
        const varRegex = /\b(unsigned|signed|int|bool)(?:\s*<\s*\d+\s*>)?\s+([A-Za-z_]\w*)\b/g;
        let vm;
        while ((vm = varRegex.exec(bodyText)) !== null) {
            const vtype = vm[1];
            const vname = vm[2];
            if (RESERVED_KEYWORDS.has(vname)) {
                continue;
            }
            const vStart = bodyBaseOffset + vm.index;
            const vNameStart = vStart + vm[0].lastIndexOf(vname);
            const vRange = new vscode.Range(
                document.positionAt(vStart),
                document.positionAt(vStart + vm[0].length)
            );
            const vSelRange = new vscode.Range(
                document.positionAt(vNameStart),
                document.positionAt(vNameStart + vname.length)
            );
            modSymbol.children.push(
                new vscode.DocumentSymbol(vname, vtype, vscode.SymbolKind.Variable, vRange, vSelRange)
            );
        }

        symbols.push(modSymbol);
        moduleRanges.push([headerStart, closeBraceIdx + 1]);
        moduleRegex.lastIndex = Math.min(masked.length, closeBraceIdx + 1);
    }

    // Standalone top-level variable declarations (if any outside modules)
    const topVarRegex = /\b(unsigned|signed|int|bool)(?:\s*<\s*\d+\s*>)?\s+([A-Za-z_]\w*)\b/g;
    let tm;
    while ((tm = topVarRegex.exec(masked)) !== null) {
        const insideMod = moduleRanges.some(([s, e]) => tm.index >= s && tm.index < e);
        if (insideMod || RESERVED_KEYWORDS.has(tm[2])) {
            continue;
        }
        const vtype = tm[1];
        const vname = tm[2];
        const vNameStart = tm.index + tm[0].lastIndexOf(vname);
        const vRange = new vscode.Range(
            document.positionAt(tm.index),
            document.positionAt(tm.index + tm[0].length)
        );
        const vSelRange = new vscode.Range(
            document.positionAt(vNameStart),
            document.positionAt(vNameStart + vname.length)
        );
        symbols.push(new vscode.DocumentSymbol(vname, vtype, vscode.SymbolKind.Variable, vRange, vSelRange));
    }

    return symbols;
}

// ============================================================================
// 2.5 Token-Aware Formatter (uniVRc)
// ============================================================================
const FORMAT_UNARY_PREV = new Set([
    '(', '[', '{', ',', ';', '?', ':', '=', '+=', '-=',
    '==', '!=', '<=', '>=', '<', '>',
    '+', '-', '*', '/', '%', '<<', '>>',
    '&', '|', '^', '~', '!', '&&', '||', 'in'
]);

const FORMAT_BINARY_OPS = new Set([
    '=', '+=', '-=',
    '==', '!=', '<=', '>=', '<', '>',
    '+', '-', '*', '/', '%', '<<', '>>',
    '&', '|', '^', '&&', '||', '?', ':'
]);

const FORMAT_SPACE_BEFORE_LPAREN = new Set(['if', 'elif', 'switch', 'case', 'for', 'while']);

function tokenizeCodeSegment(code) {
    const tokens = [];
    const re = /@[A-Za-z_]\w*|\+\+|--|\+=|-=|&&|\|\||<<|>>|==|!=|<=|>=|[A-Za-z_]\w*|\d+|[+\-*/%&|^~!<>=?;:,$(){}\[\]]/g;
    let m;
    while ((m = re.exec(code)) !== null) {
        const text = m[0];
        let kind = 'other';
        if (text.startsWith('@')) {
            kind = 'directive';
        } else if (/^\d+$/.test(text)) {
            kind = 'number';
        } else if (/^[A-Za-z_]\w*$/.test(text)) {
            kind = 'word';
        } else {
            kind = 'punct';
        }
        tokens.push({ text, kind });
    }
    return tokens;
}

function splitLineCodeAndComment(line, inBlockComment) {
    const segments = [];
    let codeBuf = '';
    let i = 0;

    while (i < line.length) {
        const ch = line[i];
        const nxt = i + 1 < line.length ? line[i + 1] : '';

        if (inBlockComment) {
            const endIdx = line.indexOf('*/', i);
            if (endIdx === -1) {
                segments.push({ type: 'comment', text: line.slice(i) });
                return { segments, inBlockComment: true };
            }
            segments.push({ type: 'comment', text: line.slice(i, endIdx + 2) });
            i = endIdx + 2;
            inBlockComment = false;
            continue;
        }

        if ((ch === '/' && nxt === '/') || ch === '#') {
            if (codeBuf.trim()) {
                segments.push({ type: 'code', text: codeBuf });
            }
            codeBuf = '';
            segments.push({ type: 'comment', text: line.slice(i).trim() });
            return { segments, inBlockComment: false };
        }

        if (ch === '/' && nxt === '*') {
            if (codeBuf.trim()) {
                segments.push({ type: 'code', text: codeBuf });
            }
            codeBuf = '';
            const endIdx = line.indexOf('*/', i + 2);
            if (endIdx === -1) {
                segments.push({ type: 'comment', text: line.slice(i).trim() });
                return { segments, inBlockComment: true };
            }
            segments.push({ type: 'comment', text: line.slice(i, endIdx + 2).trim() });
            i = endIdx + 2;
            continue;
        }

        codeBuf += ch;
        i++;
    }

    if (codeBuf.trim()) {
        segments.push({ type: 'code', text: codeBuf });
    }
    return { segments, inBlockComment };
}

function formatCodeTokens(tokens) {
    if (tokens.length === 0) {
        return '';
    }

    let out = '';
    let inTypeAngle = false;
    let prevClosedTypeAngle = false;
    let prevIsUnary = false;
    let bracketDepth = 0;
    let concatBraceDepth = 0;
    let braceStack = [];

    for (let i = 0; i < tokens.length; i++) {
        const tok = tokens[i];
        const prev = i > 0 ? tokens[i - 1] : null;
        const t = tok.text;
        const pt = prev ? prev.text : null;

        // Track unsigned<W> / signed<W> angle brackets
        const isTypeAngleOpen = t === '<' && (pt === 'unsigned' || pt === 'signed');
        const isTypeAngleClose = t === '>' && inTypeAngle;

        if (isTypeAngleOpen) {
            inTypeAngle = true;
        } else if (isTypeAngleClose) {
            inTypeAngle = false;
        }

        if (t === '[') {
            bracketDepth++;
        } else if (t === ']') {
            bracketDepth = Math.max(0, bracketDepth - 1);
        }

        const isUnary =
            t === '~' ||
            t === '!' ||
            ((t === '+' || t === '-') && (!prev || FORMAT_UNARY_PREV.has(pt)));
        const isIncDec = t === '++' || t === '--';
        const prevIsPreIncDec = prev && (pt === '++' || pt === '--') && (i < 2 || FORMAT_UNARY_PREV.has(tokens[i - 2].text));
        const isSliceColon = t === ':' && bracketDepth > 0;
        const prevIsSliceColon = pt === ':' && bracketDepth > 0;
        const isConcatBraceOpen = t === '{' && (
            pt === '$' ||
            (prev && prev.kind === 'number') ||
            (prev && prev.kind === 'word' && pt !== 'else' && pt !== 'default')
        );
        let isConcatBraceClose = false;
        if (t === '{') {
            braceStack.push(isConcatBraceOpen);
            if (isConcatBraceOpen) {
                concatBraceDepth++;
            }
        } else if (t === '}') {
            isConcatBraceClose = braceStack.length > 0 ? braceStack.pop() : false;
            if (isConcatBraceClose) {
                concatBraceDepth = Math.max(0, concatBraceDepth - 1);
            }
        }
        const prevWasConcatOpen = pt === '{' && braceStack.length > 0 && braceStack[braceStack.length - 1];

        let needSpace = false;
        if (prev) {
            if (prevIsUnary || prevIsPreIncDec) {
                needSpace = false;
            } else if (isIncDec) {
                needSpace = false;
            } else if (t === ',' || t === ';' || t === ')' || t === '[' || t === ']' || isSliceColon || prevIsSliceColon) {
                needSpace = false;
            } else if (pt === '(' || pt === '[') {
                needSpace = false;
            } else if (isConcatBraceOpen || prevWasConcatOpen || isConcatBraceClose) {
                needSpace = false;
            } else if (isTypeAngleOpen || isTypeAngleClose || (pt === '<' && inTypeAngle)) {
                needSpace = false;
            } else if (t === '(') {
                needSpace = FORMAT_SPACE_BEFORE_LPAREN.has(pt) || FORMAT_BINARY_OPS.has(pt);
            } else if (t === '{') {
                needSpace = true;
            } else if (pt === '}') {
                needSpace = true;
            } else if (pt === ',' || pt === ';') {
                needSpace = true;
            } else if (isUnary) {
                needSpace = prev.kind === 'word' || prev.kind === 'number' || pt === ')' || pt === ']' || pt === '}' || FORMAT_BINARY_OPS.has(pt);
            } else if (FORMAT_BINARY_OPS.has(t) || FORMAT_BINARY_OPS.has(pt)) {
                needSpace = true;
            } else if (prevClosedTypeAngle) {
                needSpace = tok.kind === 'word' || tok.kind === 'number';
            } else if (
                (prev.kind === 'word' || prev.kind === 'number' || prev.kind === 'directive') &&
                (tok.kind === 'word' || tok.kind === 'number' || tok.kind === 'directive')
            ) {
                needSpace = true;
            } else if ((pt === ')' || pt === ']') && (tok.kind === 'word' || tok.kind === 'number')) {
                needSpace = true;
            }
        }

        if (needSpace && out.length > 0 && !out.endsWith(' ')) {
            out += ' ';
        }
        out += t;
        prevClosedTypeAngle = isTypeAngleClose;
        prevIsUnary = isUnary;
    }

    return out;
}

function formatUniVRcCode(text, indentStr, eol) {
    const rawLines = text.split(/\r?\n/);
    const result = [];
    let braceDepth = 0;
    let parenDepth = 0;
    let inBlockComment = false;

    for (let i = 0; i < rawLines.length; i++) {
        const raw = rawLines[i];
        const trimmed = raw.trim();

        if (trimmed.length === 0) {
            result.push('');
            continue;
        }

        const wasInBlockComment = inBlockComment;
        const { segments, inBlockComment: nextInBlock } = splitLineCodeAndComment(trimmed, inBlockComment);
        inBlockComment = nextInBlock;

        const codeParts = [];
        let allTokens = [];
        const renderedParts = [];
        for (const seg of segments) {
            if (seg.type === 'code') {
                const toks = tokenizeCodeSegment(seg.text);
                allTokens = allTokens.concat(toks);
                const formatted = formatCodeTokens(toks);
                if (formatted) {
                    codeParts.push(formatted);
                    renderedParts.push(formatted);
                }
            } else {
                renderedParts.push(seg.text);
            }
        }

        // Count leading closing delimiters to dedent THIS line
        let leadCloseBraces = 0;
        let leadCloseParens = 0;
        for (const tok of allTokens) {
            if (tok.text === '}') {
                leadCloseBraces++;
            } else if (tok.text === ')') {
                leadCloseParens++;
            } else {
                break;
            }
        }

        const lineBraceDepth = Math.max(0, braceDepth - leadCloseBraces);
        const lineParenDepth = Math.max(0, parenDepth - leadCloseParens);
        const lineIndentDepth = lineBraceDepth + lineParenDepth;

        let lineOut = renderedParts.join(' ').trim();
        if (wasInBlockComment && lineOut.startsWith('*')) {
            result.push(indentStr.repeat(lineIndentDepth) + ' ' + lineOut);
        } else {
            result.push(indentStr.repeat(lineIndentDepth) + lineOut);
        }

        // Update running depths from ALL tokens on this line
        for (const tok of allTokens) {
            if (tok.text === '{') {
                braceDepth++;
            } else if (tok.text === '}') {
                braceDepth = Math.max(0, braceDepth - 1);
            } else if (tok.text === '(') {
                parenDepth++;
            } else if (tok.text === ')') {
                parenDepth = Math.max(0, parenDepth - 1);
            }
        }
    }

    return result.join(eol);
}

// ============================================================================
// 3. Main Extension Activation
// ============================================================================
function activate(context) {
    diagnosticCollection = vscode.languages.createDiagnosticCollection('univrc');
    context.subscriptions.push(diagnosticCollection);

    statusBarItem = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right, 100);
    statusBarItem.command = 'univrc.checkSyntax';
    statusBarItem.text = '$(circuit-board) uniVRc';
    statusBarItem.tooltip = 'Click to re-run uniVRc syntax analysis';
    context.subscriptions.push(statusBarItem);

    // ------------------------------------------------------------------------
    // Diagnostics & Syntax Checking (auto-detects python3/python across OSes)
    // ------------------------------------------------------------------------
    function spawnAnalyzer(document, candidates, index) {
        if (index >= candidates.length) {
            statusBarItem.text = '$(warning) uniVRc: Python not found';
            statusBarItem.tooltip = "Could not find Python with antlr4-python3-runtime. Configure 'univrc.pythonPath' in settings.";
            statusBarItem.show();
            return;
        }

        const pythonCmd = candidates[index];
        const analyzerScript = path.join(context.extensionPath, 'server', 'analyzer.py');
        const args = [analyzerScript, '--stdin'];

        let proc;
        try {
            proc = cp.spawn(pythonCmd, args, { windowsHide: true });
        } catch (spawnErr) {
            spawnAnalyzer(document, candidates, index + 1);
            return;
        }

        let stdout = '';
        let failedToStart = false;

        proc.stdout.on('data', data => { stdout += data.toString('utf8'); });

        proc.on('error', () => {
            failedToStart = true;
            spawnAnalyzer(document, candidates, index + 1);
        });

        proc.on('close', code => {
            if (failedToStart) {
                return;
            }
            if (code !== 0 && !stdout.trim()) {
                spawnAnalyzer(document, candidates, index + 1);
                return;
            }

            try {
                const results = JSON.parse(stdout.trim() || '[]');
                cachedPythonCmd = pythonCmd;

                const diags = results.map(item => {
                    const line = Math.max(0, (item.line || 1) - 1);
                    const col = Math.max(0, (item.column || 1) - 1);
                    const endLine = Math.max(0, (item.endLine || item.line || 1) - 1);
                    const endCol = Math.max(col + 1, (item.endColumn || (col + 1)) - 1);

                    const range = new vscode.Range(line, col, endLine, endCol);
                    const severity = item.severity === 'warning'
                        ? vscode.DiagnosticSeverity.Warning
                        : vscode.DiagnosticSeverity.Error;

                    return new vscode.Diagnostic(range, item.message, severity);
                });

                diagnosticCollection.set(document.uri, diags);

                const errCount = diags.filter(d => d.severity === vscode.DiagnosticSeverity.Error).length;
                const warnCount = diags.filter(d => d.severity === vscode.DiagnosticSeverity.Warning).length;

                if (errCount === 0 && warnCount === 0) {
                    statusBarItem.text = '$(check) uniVRc: Valid';
                    statusBarItem.tooltip = `uniVRc: 0 errors, 0 warnings (${pythonCmd})`;
                    statusBarItem.command = 'univrc.checkSyntax';
                } else if (errCount === 0) {
                    statusBarItem.text = `$(warning) uniVRc: ${warnCount} warning(s)`;
                    statusBarItem.tooltip = 'Semantic warnings detected. Click to view in Problems panel.';
                    statusBarItem.command = 'workbench.actions.view.problems';
                } else {
                    const extra = warnCount > 0 ? `, ${warnCount} warning(s)` : '';
                    statusBarItem.text = `$(error) uniVRc: ${errCount} error(s)${extra}`;
                    statusBarItem.tooltip = 'Errors detected. Click to view in Problems panel.';
                    statusBarItem.command = 'workbench.actions.view.problems';
                }
                statusBarItem.show();
            } catch (parseErr) {
                console.error('Error parsing analyzer output:', parseErr, stdout);
            }
        });

        try {
            proc.stdin.write(document.getText(), 'utf8');
            proc.stdin.end();
        } catch (writeErr) {
            console.error('Error sending text to analyzer:', writeErr);
        }
    }

    function runDiagnostics(document) {
        if (!document || document.languageId !== 'univrc') {
            return;
        }

        const config = vscode.workspace.getConfiguration('univrc');
        const enabled = config.get('enableSyntaxAnalysis', true);
        if (!enabled) {
            diagnosticCollection.delete(document.uri);
            statusBarItem.hide();
            return;
        }

        const candidates = getPythonCandidates(config);
        spawnAnalyzer(document, candidates, 0);
    }

    vscode.workspace.onDidChangeTextDocument(event => {
        if (event.document.languageId === 'univrc') {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => {
                runDiagnostics(event.document);
            }, 400);
        }
    }, null, context.subscriptions);

    vscode.workspace.onDidOpenTextDocument(doc => {
        if (doc.languageId === 'univrc') {
            runDiagnostics(doc);
        }
    }, null, context.subscriptions);

    vscode.workspace.onDidSaveTextDocument(doc => {
        if (doc.languageId === 'univrc') {
            runDiagnostics(doc);
            if (parseTreePanel && parseTreeDocUri && doc.uri.toString() === parseTreeDocUri.toString()) {
                refreshTreePanel('parseTree', doc);
            }
            if (astPanel && astDocUri && doc.uri.toString() === astDocUri.toString()) {
                refreshTreePanel('ast', doc);
            }
        }
    }, null, context.subscriptions);

    vscode.workspace.onDidCloseTextDocument(doc => {
        diagnosticCollection.delete(doc.uri);
    }, null, context.subscriptions);

    vscode.window.onDidChangeActiveTextEditor(editor => {
        if (editor && editor.document.languageId === 'univrc') {
            statusBarItem.show();
            runDiagnostics(editor.document);
        } else {
            statusBarItem.hide();
        }
    }, null, context.subscriptions);

    vscode.workspace.onDidChangeConfiguration(event => {
        if (
            event.affectsConfiguration('univrc.enableSyntaxAnalysis') ||
            event.affectsConfiguration('univrc.pythonPath')
        ) {
            cachedPythonCmd = null;
            vscode.workspace.textDocuments.forEach(doc => {
                if (doc.languageId === 'univrc') {
                    runDiagnostics(doc);
                }
            });
        }
    }, null, context.subscriptions);

    context.subscriptions.push(vscode.commands.registerCommand('univrc.checkSyntax', () => {
        const editor = vscode.window.activeTextEditor;
        if (editor && editor.document.languageId === 'univrc') {
            runDiagnostics(editor.document);
            vscode.window.showInformationMessage('uniVRc: Syntax check triggered.');
        } else {
            vscode.window.showInformationMessage('Open a uniVRc (.vr) file to check syntax.');
        }
    }));

    // ------------------------------------------------------------------------
    // Interactive Parse Tree & AST Visualizers (Webview, 100% offline)
    // ------------------------------------------------------------------------
    function fetchTreePayload(mode, document, candidates, index, onDone) {
        if (index >= candidates.length) {
            onDone(null, "Could not find Python with antlr4-python3-runtime. Configure 'univrc.pythonPath' in settings.");
            return;
        }
        const pythonCmd = candidates[index];
        const analyzerScript = path.join(context.extensionPath, 'server', 'analyzer.py');
        const flag = mode === 'ast' ? '--ast' : '--tree';
        const args = [analyzerScript, '--stdin', flag];
        let proc;
        try {
            proc = cp.spawn(pythonCmd, args, { windowsHide: true });
        } catch (err) {
            fetchTreePayload(mode, document, candidates, index + 1, onDone);
            return;
        }
        let stdout = '';
        let stderr = '';
        let failed = false;
        proc.stdout.on('data', d => { stdout += d.toString('utf8'); });
        proc.stderr.on('data', d => { stderr += d.toString('utf8'); });
        proc.on('error', () => {
            failed = true;
            fetchTreePayload(mode, document, candidates, index + 1, onDone);
        });
        proc.on('close', code => {
            if (failed) return;
            if (code !== 0 && !stdout.trim()) {
                fetchTreePayload(mode, document, candidates, index + 1, onDone);
                return;
            }
            try {
                const payload = JSON.parse(stdout.trim());
                cachedPythonCmd = pythonCmd;
                onDone(payload, null);
            } catch (parseErr) {
                onDone(null, `Failed to parse ANTLR4 output: ${parseErr.message} ${stderr}`);
            }
        });
        try {
            proc.stdin.write(document.getText(), 'utf8');
            proc.stdin.end();
        } catch (writeErr) {
            onDone(null, writeErr.message);
        }
    }

    function refreshTreePanel(mode, document) {
        const panel = mode === 'ast' ? astPanel : parseTreePanel;
        const label = mode === 'ast' ? 'AST' : 'Parse Tree';
        if (!panel || !document) return;
        const config = vscode.workspace.getConfiguration('univrc');
        const candidates = getPythonCandidates(config);
        fetchTreePayload(mode, document, candidates, 0, (payload, errMsg) => {
            if (errMsg) {
                vscode.window.showErrorMessage(`uniVRc ${label}: ${errMsg}`);
                return;
            }
            const curPanel = mode === 'ast' ? astPanel : parseTreePanel;
            if (!curPanel) return;
            const fileName = path.basename(document.fileName || 'uniVRc');
            curPanel.title = `${label}: ${fileName}`;
            curPanel.webview.postMessage({ type: 'update', payload, fileName });
        });
    }

    function openTreePanel(mode) {
        const isAst = mode === 'ast';
        const label = isAst ? 'AST' : 'Parse Tree';
        const editor = vscode.window.activeTextEditor;
        if (!editor || editor.document.languageId !== 'univrc') {
            vscode.window.showInformationMessage(`Open a uniVRc (.vr) file to visualize its ${label}.`);
            return;
        }
        const doc = editor.document;
        if (isAst) astDocUri = doc.uri;
        else parseTreeDocUri = doc.uri;

        const config = vscode.workspace.getConfiguration('univrc');
        const candidates = getPythonCandidates(config);

        fetchTreePayload(mode, doc, candidates, 0, (payload, errMsg) => {
            if (errMsg) {
                vscode.window.showErrorMessage(`uniVRc ${label}: ${errMsg}`);
                return;
            }
            const fileName = path.basename(doc.fileName || 'uniVRc');
            const existing = isAst ? astPanel : parseTreePanel;
            if (existing) {
                existing.reveal(vscode.ViewColumn.Beside, true);
                existing.title = `${label}: ${fileName}`;
                existing.webview.postMessage({ type: 'update', payload, fileName });
                return;
            }

            const panel = vscode.window.createWebviewPanel(
                isAst ? 'univrcAst' : 'univrcParseTree',
                `${label}: ${fileName}`,
                { viewColumn: vscode.ViewColumn.Beside, preserveFocus: true },
                { enableScripts: true, retainContextWhenHidden: true }
            );
            panel.webview.html = buildParseTreeHtml(fileName, JSON.stringify(payload), label);

            if (isAst) astPanel = panel;
            else parseTreePanel = panel;

            panel.onDidDispose(() => {
                if (isAst) {
                    astPanel = null;
                    astDocUri = null;
                } else {
                    parseTreePanel = null;
                    parseTreeDocUri = null;
                }
            }, null, context.subscriptions);

            panel.webview.onDidReceiveMessage(async msg => {
                if (!msg) return;
                const docUri = isAst ? astDocUri : parseTreeDocUri;
                if (msg.type === 'refresh') {
                    const targetDoc = vscode.workspace.textDocuments.find(
                        d => docUri && d.uri.toString() === docUri.toString()
                    ) || (vscode.window.activeTextEditor && vscode.window.activeTextEditor.document);
                    if (targetDoc && targetDoc.languageId === 'univrc') {
                        refreshTreePanel(mode, targetDoc);
                    }
                } else if (msg.type === 'jumpTo' && docUri) {
                    try {
                        const targetDoc = await vscode.workspace.openTextDocument(docUri);
                        const targetEditor = await vscode.window.showTextDocument(targetDoc, {
                            viewColumn: vscode.ViewColumn.One,
                            preserveFocus: false
                        });
                        const sl = Math.max(0, (msg.line || 1) - 1);
                        const sc = Math.max(0, (msg.column || 1) - 1);
                        const el = Math.max(sl, (msg.endLine || msg.line || 1) - 1);
                        const ec = Math.max(sc, (msg.endColumn || (sc + 1)) - 1);
                        const range = new vscode.Range(sl, sc, el, ec);
                        targetEditor.selection = new vscode.Selection(range.start, range.end);
                        targetEditor.revealRange(range, vscode.TextEditorRevealType.InCenterIfOutsideViewport);
                    } catch (navErr) {
                        console.error(`${label} jumpTo error:`, navErr);
                    }
                } else if (msg.type === 'exportSvg' && msg.content) {
                    const baseName = docUri
                        ? path.basename(docUri.fsPath, path.extname(docUri.fsPath))
                        : 'univrc';
                    const suffix = isAst ? 'ast' : 'parse_tree';
                    const defaultUri = docUri
                        ? vscode.Uri.file(path.join(path.dirname(docUri.fsPath), `${baseName}_${suffix}.svg`))
                        : undefined;
                    const saveUri = await vscode.window.showSaveDialog({
                        defaultUri,
                        filters: { 'SVG Image': ['svg'] },
                        saveLabel: `Export ${label} SVG`
                    });
                    if (saveUri) {
                        fs.writeFileSync(saveUri.fsPath, msg.content, 'utf8');
                        vscode.window.showInformationMessage(`Saved ${label} SVG to ${path.basename(saveUri.fsPath)}`);
                    }
                }
            }, null, context.subscriptions);
        });
    }

    context.subscriptions.push(vscode.commands.registerCommand('univrc.showParseTree', () => openTreePanel('parseTree')));
    context.subscriptions.push(vscode.commands.registerCommand('univrc.showAst', () => openTreePanel('ast')));

    // ------------------------------------------------------------------------
    // 4. Hover Provider
    // ------------------------------------------------------------------------
    context.subscriptions.push(vscode.languages.registerHoverProvider('univrc', {
        provideHover(document, position) {
            const range = document.getWordRangeAtPosition(position, /@[a-zA-Z_]\w*|\$|=|\b[a-zA-Z_]\w*\b/);
            if (!range) {
                return null;
            }

            const word = document.getText(range);
            const docInfo = HOVER_DOCS[word] || HOVER_DOCS[word.toUpperCase()];

            if (docInfo) {
                const md = new vscode.MarkdownString();
                md.appendMarkdown(`### ${docInfo.title}\n\n`);
                md.appendMarkdown(`${docInfo.desc}\n\n`);
                if (docInfo.example) {
                    md.appendCodeblock(docInfo.example, 'univrc');
                }
                return new vscode.Hover(md, range);
            }

            return null;
        }
    }));

    // ------------------------------------------------------------------------
    // 5. Document Outline & Symbols Provider (Multi-line, CRLF/LF safe)
    // ------------------------------------------------------------------------
    context.subscriptions.push(vscode.languages.registerDocumentSymbolProvider('univrc', {
        provideDocumentSymbols(document) {
            return extractDocumentSymbols(document);
        }
    }));

    // ------------------------------------------------------------------------
    // 6. Auto-Formatter (Shift + Alt + F, token-aware, preserves CRLF/LF)
    // ------------------------------------------------------------------------
    context.subscriptions.push(vscode.languages.registerDocumentFormattingEditProvider('univrc', {
        provideDocumentFormattingEdits(document, options) {
            const text = document.getText();
            const eol = document.eol === vscode.EndOfLine.CRLF ? '\r\n' : '\n';
            const tabSize = options.tabSize || 4;
            const indentStr = options.insertSpaces ? ' '.repeat(tabSize) : '\t';
            const formattedText = formatUniVRcCode(text, indentStr, eol);

            if (formattedText === text) {
                return [];
            }

            const fullRange = new vscode.Range(
                document.positionAt(0),
                document.positionAt(text.length)
            );
            return [vscode.TextEdit.replace(fullRange, formattedText)];
        }
    }));

    // ------------------------------------------------------------------------
    // 7. Go to Definition Provider (F12 / Ctrl+Click)
    // ------------------------------------------------------------------------
    context.subscriptions.push(vscode.languages.registerDefinitionProvider('univrc', {
        provideDefinition(document, position) {
            const range = document.getWordRangeAtPosition(position, /[a-zA-Z_]\w*/);
            if (!range) {
                return null;
            }

            const word = document.getText(range);
            if (RESERVED_KEYWORDS.has(word) || word.startsWith('@')) {
                return null;
            }

            const lines = document.getText().split(/\r?\n/);
            const declPatterns = [
                new RegExp(`\\b(?:in|out)\\s+(?:(?:unsigned|signed)(?:<\\d+>)?|int|bool)?\\s*(${word})\\b`),
                new RegExp(`\\b(?:unsigned|signed)(?:<\\d+>)?\\s+(${word})\\b`),
                new RegExp(`\\b(?:int|bool)\\s+(${word})\\b`),
                new RegExp(`@MODULE\\s+(${word})\\s*\\(`)
            ];

            const searchOrder = [];
            for (let i = position.line; i >= 0; i--) searchOrder.push(i);
            for (let i = position.line + 1; i < lines.length; i++) searchOrder.push(i);

            for (const lineIdx of searchOrder) {
                const line = lines[lineIdx];
                const trimmed = line.trim();
                if (trimmed.startsWith('//') || trimmed.startsWith('#') || trimmed.startsWith('/*') || trimmed.startsWith('*')) {
                    continue;
                }

                for (const pattern of declPatterns) {
                    if (pattern.test(line)) {
                        const col = line.indexOf(word);
                        if (col !== -1) {
                            return new vscode.Location(document.uri, new vscode.Position(lineIdx, col));
                        }
                    }
                }
            }

            return null;
        }
    }));

    // ------------------------------------------------------------------------
    // 8. Rename Symbol Provider (F2)
    // ------------------------------------------------------------------------
    context.subscriptions.push(vscode.languages.registerRenameProvider('univrc', {
        provideRenameEdits(document, position, newName) {
            if (!/^[a-zA-Z_]\w*$/.test(newName)) {
                throw new Error(`'${newName}' is not a valid uniVRc identifier.`);
            }

            const range = document.getWordRangeAtPosition(position, /[a-zA-Z_]\w*/);
            if (!range) {
                return null;
            }

            const oldName = document.getText(range);
            if (RESERVED_KEYWORDS.has(oldName) || oldName.startsWith('@')) {
                throw new Error(`Cannot rename reserved keyword or directive '${oldName}'.`);
            }

            const workspaceEdit = new vscode.WorkspaceEdit();
            const lines = document.getText().split(/\r?\n/);
            const regex = new RegExp(`\\b${oldName}\\b`, 'g');

            for (let i = 0; i < lines.length; i++) {
                const line = lines[i];
                const trimmed = line.trim();
                if (trimmed.startsWith('//') || trimmed.startsWith('#') || trimmed.startsWith('/*') || trimmed.startsWith('*')) {
                    continue;
                }

                const slIdx = line.indexOf('//');
                const hashIdx = line.indexOf('#');
                let cutIdx = line.length;
                if (slIdx !== -1) cutIdx = Math.min(cutIdx, slIdx);
                if (hashIdx !== -1) cutIdx = Math.min(cutIdx, hashIdx);
                const codePart = line.substring(0, cutIdx);

                let match;
                while ((match = regex.exec(codePart)) !== null) {
                    const replaceRange = new vscode.Range(i, match.index, i, match.index + oldName.length);
                    workspaceEdit.replace(document.uri, replaceRange, newName);
                }
            }

            return workspaceEdit;
        }
    }));

    // Initial check for any already-open uniVRc documents
    vscode.workspace.textDocuments.forEach(doc => {
        if (doc.languageId === 'univrc') {
            runDiagnostics(doc);
        }
    });
    if (vscode.window.activeTextEditor && vscode.window.activeTextEditor.document.languageId === 'univrc') {
        statusBarItem.show();
    }
}

function deactivate() {
    if (diagnosticCollection) {
        diagnosticCollection.clear();
    }
}

module.exports = {
    activate,
    deactivate
};

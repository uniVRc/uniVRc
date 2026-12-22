/**
 * Offline interactive SVG Parse Tree Webview generator for uniVRc.
 * Modeled after Mike Lischke's ANTLR4 Parse Tree visualizer with
 * per-node expand/collapse, multi-module folding, pan/zoom, search, and SVG export.
 */

const crypto = require('crypto');

function getNonce() {
    return crypto.randomBytes(16).toString('base64');
}

function escapeHtml(text) {
    return String(text || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

function buildParseTreeHtml(fileName, payloadJson, modeLabel = 'Parse Tree') {
    const nonce = getNonce();
    const safeTitle = escapeHtml(fileName || 'uniVRc');
    const safeMode = escapeHtml(modeLabel || 'Parse Tree');
    const isAst = modeLabel === 'AST';
    // Safely embed JSON inside inline <script>
    const safeJson = String(payloadJson || '{}')
        .replace(/</g, '\\u003c')
        .replace(/\u2028/g, '\\u2028')
        .replace(/\u2029/g, '\\u2029');

    return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'nonce-${nonce}';" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>uniVRc ${safeMode} — ${safeTitle}</title>
<style>
  :root {
    --bg: var(--vscode-editor-background, #1e1e1e);
    --fg: var(--vscode-editor-foreground, #d4d4d4);
    --bar-bg: var(--vscode-editorGroupHeader-tabsBackground, #252526);
    --border: var(--vscode-panel-border, #3c3c3c);
    --btn-bg: var(--vscode-button-secondaryBackground, #3a3d41);
    --btn-fg: var(--vscode-button-secondaryForeground, #f0f0f0);
    --btn-hover: var(--vscode-button-secondaryHoverBackground, #45494e);
    --accent: var(--vscode-focusBorder, #3794ff);
    --input-bg: var(--vscode-input-background, #3c3c3c);
    --input-fg: var(--vscode-input-foreground, #f0f0f0);
    --muted: var(--vscode-descriptionForeground, #9da5b4);
    --rule-fill: #243040;
    --rule-stroke: #4c82c3;
    --struct-fill: #2e2545;
    --struct-stroke: #9b72cf;
    --module-fill: #1f3a3d;
    --module-stroke: #3aa6b9;
    --token-fill: #283626;
    --token-stroke: #6ab04c;
    --punct-fill: #2b2b2b;
    --punct-stroke: #666666;
    --error-fill: #4a1e22;
    --error-stroke: #f14c4c;
    --edge: #6f7c8c;
    --match-stroke: #f5b700;
  }

  body.vscode-light {
    --rule-fill: #eef4fc;
    --rule-stroke: #3470b5;
    --struct-fill: #f3ecfc;
    --struct-stroke: #7a4eb8;
    --module-fill: #e7f6f8;
    --module-stroke: #1b8091;
    --token-fill: #edf7ea;
    --token-stroke: #3d8b2e;
    --punct-fill: #f4f4f4;
    --punct-stroke: #a0a0a0;
    --error-fill: #fdeaea;
    --error-stroke: #d12c2c;
    --edge: #8d99a6;
  }

  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: var(--bg);
    color: var(--fg);
    font-family: var(--vscode-font-family, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif);
    font-size: 12px;
    user-select: none;
  }

  #app {
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100%;
  }

  #toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 6px;
    padding: 6px 10px;
    background: var(--bar-bg);
    border-bottom: 1px solid var(--border);
    z-index: 10;
  }

  .title-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-weight: 600;
    margin-right: 6px;
    padding-right: 10px;
    border-right: 1px solid var(--border);
    white-space: nowrap;
  }

  .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--module-stroke);
  }
  .dot.err { background: var(--error-stroke); }

  button {
    background: var(--btn-bg);
    color: var(--btn-fg);
    border: 1px solid transparent;
    border-radius: 4px;
    padding: 3px 8px;
    font-size: 11px;
    cursor: pointer;
    white-space: nowrap;
    line-height: 1.4;
  }
  button:hover { background: var(--btn-hover); }
  button.active {
    border-color: var(--accent);
    background: rgba(55, 148, 255, 0.2);
  }

  .sep {
    width: 1px;
    height: 18px;
    background: var(--border);
    margin: 0 2px;
  }

  #search {
    background: var(--input-bg);
    color: var(--input-fg);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 3px 8px;
    font-size: 11px;
    width: 155px;
    outline: none;
  }
  #search:focus { border-color: var(--accent); }

  #matchInfo {
    color: var(--muted);
    font-size: 11px;
    min-width: 36px;
  }

  #viewport {
    position: relative;
    flex: 1;
    overflow: hidden;
    cursor: grab;
    background-image: radial-gradient(rgba(128, 128, 128, 0.16) 1px, transparent 1px);
    background-size: 20px 20px;
  }
  #viewport.panning { cursor: grabbing; }

  #treeSvg {
    width: 100%;
    height: 100%;
    display: block;
  }

  .edge {
    fill: none;
    stroke: var(--edge);
    stroke-width: 1.35;
    stroke-linecap: round;
  }

  .node-group { cursor: pointer; }
  .node-rect {
    stroke-width: 1.4;
    rx: 7;
    ry: 7;
    transition: stroke-width 0.1s;
  }
  .node-group.rule .node-rect { fill: var(--rule-fill); stroke: var(--rule-stroke); }
  .node-group.struct .node-rect { fill: var(--struct-fill); stroke: var(--struct-stroke); }
  .node-group.module .node-rect { fill: var(--module-fill); stroke: var(--module-stroke); stroke-width: 1.8; }
  .node-group.token .node-rect { fill: var(--token-fill); stroke: var(--token-stroke); rx: 4; ry: 4; }
  .node-group.punct .node-rect { fill: var(--punct-fill); stroke: var(--punct-stroke); rx: 4; ry: 4; opacity: 0.85; }
  .node-group.error .node-rect { fill: var(--error-fill); stroke: var(--error-stroke); stroke-width: 2; }
  .node-group.collapsed .node-rect { stroke-dasharray: 5 3; }
  .node-group.selected .node-rect { stroke: var(--accent); stroke-width: 2.5; }
  .node-group.match .node-rect { stroke: var(--match-stroke); stroke-width: 2.6; }
  .node-group:hover .node-rect { stroke-width: 2.2; filter: brightness(1.08); }

  .node-title {
    fill: var(--fg);
    font-size: 11.5px;
    font-weight: 600;
    dominant-baseline: central;
    text-anchor: middle;
    pointer-events: none;
  }
  .node-group.token .node-title,
  .node-group.punct .node-title,
  .node-group.error .node-title {
    font-family: var(--vscode-editor-font-family, "Consolas", "Fira Code", monospace);
    font-weight: 600;
  }
  .node-sub {
    fill: var(--muted);
    font-size: 9.5px;
    dominant-baseline: central;
    text-anchor: middle;
    pointer-events: none;
  }

  .toggle-btn { cursor: pointer; }
  .toggle-circle {
    fill: var(--bar-bg);
    stroke: var(--edge);
    stroke-width: 1.2;
  }
  .toggle-btn:hover .toggle-circle {
    stroke: var(--accent);
    fill: var(--btn-hover);
  }
  .toggle-sign {
    fill: var(--fg);
    font-size: 11px;
    font-weight: 700;
    dominant-baseline: central;
    text-anchor: middle;
    pointer-events: none;
  }

  .count-pill {
    fill: var(--accent);
    rx: 8;
    ry: 8;
  }
  .count-text {
    fill: #ffffff;
    font-size: 9.5px;
    font-weight: 700;
    dominant-baseline: central;
    text-anchor: middle;
    pointer-events: none;
  }

  #tooltip {
    position: absolute;
    display: none;
    pointer-events: none;
    background: var(--vscode-editorHoverWidget-background, #252526);
    color: var(--vscode-editorHoverWidget-foreground, #cccccc);
    border: 1px solid var(--vscode-editorHoverWidget-border, #454545);
    border-radius: 5px;
    padding: 6px 9px;
    font-size: 11px;
    line-height: 1.45;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
    max-width: 300px;
    z-index: 20;
    white-space: pre-line;
  }

  #emptyState {
    position: absolute;
    inset: 0;
    display: none;
    align-items: center;
    justify-content: center;
    color: var(--muted);
    font-size: 13px;
  }

  #statusbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 4px 10px;
    background: var(--bar-bg);
    border-top: 1px solid var(--border);
    color: var(--muted);
    font-size: 11px;
    white-space: nowrap;
  }
  #selectedInfo {
    overflow: hidden;
    text-overflow: ellipsis;
  }
</style>
</head>
<body>
<div id="app">
  <div id="toolbar">
    <span class="title-badge">
      <span id="statusDot" class="dot"></span>
      <span id="fileTitle">${safeTitle}</span>
    </span>
    <button id="btnExpandAll" title="Expand all rule nodes">Expand All</button>
    <button id="btnCollapseAll" title="Collapse all rule nodes except root">Collapse All</button>
    <button id="btnCollapseModules" title="Show program with every @MODULE collapsed">Fold Modules</button>
    <span class="sep"></span>
    <button id="btnOrientation" title="Toggle vertical / horizontal layout">Top-Down</button>
    <button id="btnEdges" title="Toggle curved / orthogonal edges">Curved</button>
    ${isAst ? '' : '<button id="btnPunct" class="active" title="Hide punctuation tokens (; , ( ) { } [ ] :)">No Punct</button>'}
    <span class="sep"></span>
    <button id="btnZoomOut" title="Zoom out">−</button>
    <button id="btnZoomIn" title="Zoom in">+</button>
    <button id="btnFit" title="Fit tree in view">Fit</button>
    <span class="sep"></span>
    <input id="search" type="text" placeholder="Search rule or token..." />
    <span id="matchInfo"></span>
    <span class="sep"></span>
    <button id="btnRefresh" title="Re-parse active .vr file">Refresh</button>
    <button id="btnExport" title="Export visible parse tree as SVG">Export SVG</button>
  </div>

  <div id="viewport">
    <svg id="treeSvg" xmlns="http://www.w3.org/2000/svg">
      <g id="panZoomGroup">
        <g id="edgesLayer"></g>
        <g id="nodesLayer"></g>
      </g>
    </svg>
    <div id="tooltip"></div>
    <div id="emptyState">No parse tree available for this document.</div>
  </div>

  <div id="statusbar">
    <span id="statsText"></span>
    <span id="selectedInfo">Click a node to jump to source · Double-click or click +/− to fold</span>
  </div>
</div>

<script nonce="${nonce}">
(function () {
  const vscode = acquireVsCodeApi();
  const SVG_NS = 'http://www.w3.org/2000/svg';

  const STRUCT_RULES = new Set([
    'ifStmt', 'switchStmt', 'caseClause', 'defaultClause',
    'forStmt', 'whileStmt', 'portDecl', 'varDecl', 'assignStmt',
    'augAssignStmt', 'incDecStmt', 'TernaryOp', 'Then', 'Else', 'Elif', 'Cond'
  ]);

  let payload = ${safeJson};
  let rootNode = null;
  let pathToNode = new Map();
  let collapsedPaths = new Set();

  let horizontal = false;
  let curvedEdges = true;
  let hidePunct = true;
  let selectedPath = null;
  let searchQuery = '';
  let matches = [];
  let activeMatchIdx = -1;

  // Viewport transform
  let scale = 1;
  let tx = 40;
  let ty = 30;
  let lastBounds = { minX: 0, minY: 0, maxX: 400, maxY: 200 };

  // DOM refs
  const viewport = document.getElementById('viewport');
  const svg = document.getElementById('treeSvg');
  const panZoomGroup = document.getElementById('panZoomGroup');
  const edgesLayer = document.getElementById('edgesLayer');
  const nodesLayer = document.getElementById('nodesLayer');
  const tooltip = document.getElementById('tooltip');
  const emptyState = document.getElementById('emptyState');
  const statsText = document.getElementById('statsText');
  const selectedInfo = document.getElementById('selectedInfo');
  const statusDot = document.getElementById('statusDot');
  const fileTitle = document.getElementById('fileTitle');
  const searchInput = document.getElementById('search');
  const matchInfo = document.getElementById('matchInfo');

  const btnOrientation = document.getElementById('btnOrientation');
  const btnEdges = document.getElementById('btnEdges');
  const btnPunct = document.getElementById('btnPunct');

  function makeEl(tag, attrs, parent) {
    const el = document.createElementNS(SVG_NS, tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        el.setAttribute(k, String(v));
      }
    }
    if (parent) parent.appendChild(el);
    return el;
  }

  function assignPaths(node, parentPath, indexInParent) {
    if (!node) return;
    const key = node.kind === 'rule'
      ? (node.summary ? node.name + ':' + node.summary : node.name)
      : (node.name + ':' + node.text);
    const p = parentPath ? (parentPath + '/' + key + '[' + indexInParent + ']') : key;
    node._path = p;
    pathToNode.set(p, node);
    if (Array.isArray(node.children)) {
      node.children.forEach((c, idx) => assignPaths(c, p, idx));
    }
  }

  function visibleChildren(node) {
    if (!node || node.kind !== 'rule') return [];
    if (collapsedPaths.has(node._path)) return [];
    const list = [];
    for (const ch of (node.children || [])) {
      if (hidePunct && ch.kind === 'token' && (ch.isPunct || ch.name === 'EOF')) {
        continue;
      }
      list.push(ch);
    }
    return list;
  }

  function nodeCategory(node) {
    if (node.kind === 'error') return 'error';
    if (node.kind === 'token') return node.isPunct ? 'punct' : 'token';
    if (node.name === 'moduleDef') return 'module';
    if (STRUCT_RULES.has(node.name)) return 'struct';
    return 'rule';
  }

  function nodeDisplay(node) {
    if (node.kind === 'error') {
      return { title: node.text || 'ERROR', sub: 'ERROR' };
    }
    if (node.kind === 'token') {
      const txt = node.name === 'EOF' ? '<EOF>' : node.text;
      return { title: txt.length > 22 ? txt.slice(0, 20) + '…' : txt, sub: node.name };
    }
    const title = node.alt ? (node.name + ' (' + node.alt + ')') : node.name;
    const sub = node.summary || '';
    return { title, sub };
  }

  function measureNode(node) {
    const disp = nodeDisplay(node);
    const titleLen = disp.title.length;
    const subLen = disp.sub.length;
    const textW = Math.max(titleLen * 6.9, subLen * 5.8);
    const w = Math.max(66, Math.min(240, textW + 24));
    const h = disp.sub ? 42 : 30;
    node._title = disp.title;
    node._sub = disp.sub;
    node._w = w;
    node._h = h;
  }

  function layoutTree(root) {
    if (!root) return { nodes: [], edges: [] };
    const hGap = horizontal ? 56 : 18;
    const vGap = horizontal ? 16 : 50;
    const placedNodes = [];
    const placedEdges = [];

    let cursor = 0;

    function compute(node, depth) {
      measureNode(node);
      const kids = visibleChildren(node);
      node._depth = depth;
      node._kids = kids;

      if (kids.length === 0) {
        const span = horizontal ? node._h : node._w;
        node._breadth = cursor + span / 2;
        cursor += span + (horizontal ? vGap : hGap);
      } else {
        for (const k of kids) compute(k, depth + 1);
        const first = kids[0]._breadth;
        const last = kids[kids.length - 1]._breadth;
        node._breadth = (first + last) / 2;
      }
    }

    compute(root, 0);

    // Compute per-level depth coordinates so wide/tall nodes never collide
    const levelSize = [];
    function collectLevels(node) {
      const d = node._depth;
      const dim = horizontal ? node._w : node._h;
      levelSize[d] = Math.max(levelSize[d] || 0, dim);
      for (const k of node._kids) collectLevels(k);
    }
    collectLevels(root);

    const levelPos = [0];
    for (let d = 1; d < levelSize.length; d++) {
      levelPos[d] = levelPos[d - 1] + levelSize[d - 1] + (horizontal ? hGap : vGap);
    }

    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;

    function finalize(node) {
      if (horizontal) {
        node._x = levelPos[node._depth] + node._w / 2;
        node._y = node._breadth;
      } else {
        node._x = node._breadth;
        node._y = levelPos[node._depth] + node._h / 2;
      }
      minX = Math.min(minX, node._x - node._w / 2);
      minY = Math.min(minY, node._y - node._h / 2);
      maxX = Math.max(maxX, node._x + node._w / 2);
      maxY = Math.max(maxY, node._y + node._h / 2);
      placedNodes.push(node);
      for (const k of node._kids) {
        placedEdges.push([node, k]);
        finalize(k);
      }
    }
    finalize(root);

    lastBounds = {
      minX: isFinite(minX) ? minX : 0,
      minY: isFinite(minY) ? minY : 0,
      maxX: isFinite(maxX) ? maxX : 400,
      maxY: isFinite(maxY) ? maxY : 200
    };
    return { nodes: placedNodes, edges: placedEdges };
  }

  function applyTransform() {
    panZoomGroup.setAttribute('transform', 'translate(' + tx + ',' + ty + ') scale(' + scale + ')');
  }

  function fitView() {
    const rect = viewport.getBoundingClientRect();
    const pad = 42;
    const bw = Math.max(100, lastBounds.maxX - lastBounds.minX);
    const bh = Math.max(80, lastBounds.maxY - lastBounds.minY);
    const sx = (rect.width - pad * 2) / bw;
    const sy = (rect.height - pad * 2) / bh;
    scale = Math.max(0.15, Math.min(1.6, Math.min(sx, sy)));
    tx = (rect.width - bw * scale) / 2 - lastBounds.minX * scale;
    ty = Math.max(pad - lastBounds.minY * scale, (rect.height - bh * scale) / 2 - lastBounds.minY * scale);
    applyTransform();
  }

  function centerOnNode(node) {
    if (!node) return;
    const rect = viewport.getBoundingClientRect();
    scale = Math.max(scale, 0.85);
    tx = rect.width / 2 - node._x * scale;
    ty = rect.height / 2 - node._y * scale;
    applyTransform();
  }

  function buildEdgePath(parent, child) {
    if (horizontal) {
      const x1 = parent._x + parent._w / 2;
      const y1 = parent._y;
      const x2 = child._x - child._w / 2;
      const y2 = child._y;
      if (curvedEdges) {
        const mx = (x1 + x2) / 2;
        return 'M' + x1 + ',' + y1 + ' C' + mx + ',' + y1 + ' ' + mx + ',' + y2 + ' ' + x2 + ',' + y2;
      }
      const mx = x1 + (x2 - x1) * 0.48;
      return 'M' + x1 + ',' + y1 + ' L' + mx + ',' + y1 + ' L' + mx + ',' + y2 + ' L' + x2 + ',' + y2;
    }
    const x1 = parent._x;
    const y1 = parent._y + parent._h / 2;
    const x2 = child._x;
    const y2 = child._y - child._h / 2;
    if (curvedEdges) {
      const my = (y1 + y2) / 2;
      return 'M' + x1 + ',' + y1 + ' C' + x1 + ',' + my + ' ' + x2 + ',' + my + ' ' + x2 + ',' + y2;
    }
    const my = y1 + (y2 - y1) * 0.48;
    return 'M' + x1 + ',' + y1 + ' L' + x1 + ',' + my + ' L' + x2 + ',' + my + ' L' + x2 + ',' + y2;
  }

  function toggleCollapse(node) {
    if (!node || node.kind !== 'rule' || !node.children || node.children.length === 0) return;
    if (collapsedPaths.has(node._path)) {
      collapsedPaths.delete(node._path);
    } else {
      collapsedPaths.add(node._path);
    }
    render();
  }

  function render() {
    edgesLayer.innerHTML = '';
    nodesLayer.innerHTML = '';

    if (!rootNode) {
      emptyState.style.display = 'flex';
      return;
    }
    emptyState.style.display = 'none';

    const matchSet = new Set(matches.map(m => m._path));
    const { nodes, edges } = layoutTree(rootNode);

    for (const [p, c] of edges) {
      makeEl('path', { class: 'edge', d: buildEdgePath(p, c) }, edgesLayer);
    }

    for (const node of nodes) {
      const cat = nodeCategory(node);
      const isCollapsed = collapsedPaths.has(node._path);
      const classes = ['node-group', cat];
      if (isCollapsed) classes.push('collapsed');
      if (node._path === selectedPath) classes.push('selected');
      if (matchSet.has(node._path)) classes.push('match');

      const g = makeEl('g', { class: classes.join(' ') }, nodesLayer);
      const rx = node._x - node._w / 2;
      const ry = node._y - node._h / 2;

      makeEl('rect', {
        class: 'node-rect',
        x: rx,
        y: ry,
        width: node._w,
        height: node._h
      }, g);

      if (node._sub) {
        const t1 = makeEl('text', { class: 'node-title', x: node._x, y: node._y - 7 }, g);
        t1.textContent = node._title;
        const t2 = makeEl('text', { class: 'node-sub', x: node._x, y: node._y + 9 }, g);
        t2.textContent = node._sub;
      } else {
        const t1 = makeEl('text', { class: 'node-title', x: node._x, y: node._y }, g);
        t1.textContent = node._title;
      }

      // Collapse / expand badge on rule nodes with children
      const hasKids = node.kind === 'rule' && node.children && node.children.length > 0;
      if (hasKids) {
        const bx = horizontal ? (node._x + node._w / 2) : node._x;
        const by = horizontal ? node._y : (node._y + node._h / 2);
        const btn = makeEl('g', { class: 'toggle-btn' }, g);
        makeEl('circle', { class: 'toggle-circle', cx: bx, cy: by, r: 7.5 }, btn);
        const sign = makeEl('text', { class: 'toggle-sign', x: bx, y: by - 0.5 }, btn);
        sign.textContent = isCollapsed ? '+' : '−';
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          toggleCollapse(node);
        });

        if (isCollapsed && node.descendants > 0) {
          const label = '+' + node.descendants;
          const pw = Math.max(24, label.length * 6 + 10);
          const px = horizontal ? (bx + 12) : (bx - pw / 2);
          const py = horizontal ? (by - 8) : (by + 11);
          makeEl('rect', { class: 'count-pill', x: px, y: py, width: pw, height: 15 }, g);
          const pt = makeEl('text', { class: 'count-text', x: px + pw / 2, y: py + 7.5 }, g);
          pt.textContent = label;
        }
      }

      // Single click: select & jump to source
      g.addEventListener('click', (e) => {
        e.stopPropagation();
        selectedPath = node._path;
        const span = 'L' + node.line + ':' + node.column + ' – L' + node.endLine + ':' + node.endColumn;
        selectedInfo.textContent = (node.kind === 'rule' ? node.name : node.name + ' "' + node.text + '"')
          + (node.summary ? ' (' + node.summary + ')' : '') + '  ·  ' + span;
        vscode.postMessage({
          type: 'jumpTo',
          line: node.line,
          column: node.column,
          endLine: node.endLine,
          endColumn: node.endColumn
        });
        render();
      });

      // Double click: collapse / expand subtree
      g.addEventListener('dblclick', (e) => {
        e.stopPropagation();
        if (hasKids) toggleCollapse(node);
      });

      // Tooltip
      g.addEventListener('mouseenter', (e) => {
        const lines = [];
        lines.push(node.kind === 'rule'
          ? ('Rule: ' + node.name + (node.alt ? ' [' + node.alt + ']' : ''))
          : (node.kind === 'error' ? 'Syntax Error Node' : 'Token: ' + node.name));
        if (node.summary) lines.push('Summary: ' + node.summary);
        if (node.text) lines.push('Text: ' + node.text);
        lines.push('Range: L' + node.line + ':' + node.column + ' → L' + node.endLine + ':' + node.endColumn);
        if (hasKids) lines.push('Children: ' + node.children.length + ' · Descendants: ' + node.descendants);
        tooltip.textContent = lines.join('\\n');
        tooltip.style.display = 'block';
        positionTooltip(e);
      });
      g.addEventListener('mousemove', positionTooltip);
      g.addEventListener('mouseleave', () => { tooltip.style.display = 'none'; });
    }

    applyTransform();
  }

  function positionTooltip(e) {
    const vr = viewport.getBoundingClientRect();
    let x = e.clientX - vr.left + 14;
    let y = e.clientY - vr.top + 14;
    if (x + 240 > vr.width) x = Math.max(8, x - 250);
    if (y + 90 > vr.height) y = Math.max(8, y - 96);
    tooltip.style.left = x + 'px';
    tooltip.style.top = y + 'px';
  }

  function runSearch(query, jumpFirst) {
    searchQuery = (query || '').trim().toLowerCase();
    matches = [];
    activeMatchIdx = -1;
    if (!searchQuery || !rootNode) {
      matchInfo.textContent = '';
      render();
      return;
    }

    function walk(node, ancestors) {
      const hay = (node.name + ' ' + (node.alt || '') + ' ' + (node.summary || '') + ' ' + (node.text || '')).toLowerCase();
      if (hay.includes(searchQuery)) {
        matches.push(node);
        for (const a of ancestors) collapsedPaths.delete(a._path);
      }
      if (node.children) {
        ancestors.push(node);
        for (const c of node.children) walk(c, ancestors);
        ancestors.pop();
      }
    }
    walk(rootNode, []);
    matchInfo.textContent = matches.length ? ('1/' + matches.length) : '0';
    render();
    if (jumpFirst && matches.length > 0) {
      activeMatchIdx = 0;
      selectedPath = matches[0]._path;
      render();
      centerOnNode(matches[0]);
    }
  }

  function loadData(newPayload, newFileName, shouldFit) {
    payload = newPayload || {};
    if (newFileName) fileTitle.textContent = newFileName;
    pathToNode = new Map();
    rootNode = payload.tree || null;
    if (rootNode) {
      assignPaths(rootNode, '', 0);
      // Drop collapsed paths that no longer exist
      const next = new Set();
      for (const p of collapsedPaths) {
        if (pathToNode.has(p)) next.add(p);
      }
      collapsedPaths = next;
    }

    const st = payload.stats || {};
    const errCount = (payload.diagnostics || []).length;
    statusDot.classList.toggle('err', errCount > 0);
    statsText.textContent =
      'Modules: ' + (st.modules || 0) +
      '  ·  Rules: ' + (st.rules || 0) +
      '  ·  Tokens: ' + (st.tokens || 0) +
      '  ·  Depth: ' + (st.depth || 0) +
      '  ·  Errors: ' + errCount;

    if (searchQuery) {
      runSearch(searchQuery, false);
    } else {
      render();
    }
    if (shouldFit) {
      requestAnimationFrame(fitView);
    }
  }

  function foldModules() {
    collapsedPaths.clear();
    function walk(node) {
      if (!node || !node.children) return;
      if (node.name === 'moduleDef') {
        collapsedPaths.add(node._path);
        return;
      }
      for (const c of node.children) walk(c);
    }
    walk(rootNode);
    render();
    requestAnimationFrame(fitView);
  }

  // Toolbar bindings
  document.getElementById('btnExpandAll').addEventListener('click', () => {
    collapsedPaths.clear();
    render();
    requestAnimationFrame(fitView);
  });
  document.getElementById('btnCollapseAll').addEventListener('click', () => {
    collapsedPaths.clear();
    function walk(node, depth) {
      if (!node || node.kind !== 'rule' || !node.children || node.children.length === 0) return;
      if (depth >= 1) collapsedPaths.add(node._path);
      for (const c of node.children) walk(c, depth + 1);
    }
    walk(rootNode, 0);
    render();
    requestAnimationFrame(fitView);
  });
  document.getElementById('btnCollapseModules').addEventListener('click', foldModules);

  btnOrientation.addEventListener('click', () => {
    horizontal = !horizontal;
    btnOrientation.textContent = horizontal ? 'Left-Right' : 'Top-Down';
    btnOrientation.classList.toggle('active', horizontal);
    render();
    requestAnimationFrame(fitView);
  });

  btnEdges.addEventListener('click', () => {
    curvedEdges = !curvedEdges;
    btnEdges.textContent = curvedEdges ? 'Curved' : 'Orthogonal';
    btnEdges.classList.toggle('active', !curvedEdges);
    render();
  });

  btnPunct && btnPunct.addEventListener('click', () => {
    hidePunct = !hidePunct;
    btnPunct.classList.toggle('active', hidePunct);
    btnPunct.textContent = hidePunct ? 'No Punct' : 'All Tokens';
    render();
    requestAnimationFrame(fitView);
  });

  document.getElementById('btnZoomIn').addEventListener('click', () => {
    scale = Math.min(3.5, scale * 1.2);
    applyTransform();
  });
  document.getElementById('btnZoomOut').addEventListener('click', () => {
    scale = Math.max(0.12, scale / 1.2);
    applyTransform();
  });
  document.getElementById('btnFit').addEventListener('click', fitView);
  document.getElementById('btnRefresh').addEventListener('click', () => {
    vscode.postMessage({ type: 'refresh' });
  });

  document.getElementById('btnExport').addEventListener('click', () => {
    const pad = 24;
    const vx = lastBounds.minX - pad;
    const vy = lastBounds.minY - pad;
    const vw = Math.max(200, lastBounds.maxX - lastBounds.minX + pad * 2);
    const vh = Math.max(120, lastBounds.maxY - lastBounds.minY + pad * 2);
    const cloned = panZoomGroup.cloneNode(true);
    cloned.removeAttribute('transform');
    const style = document.querySelector('style').textContent;
    const out =
      '<?xml version="1.0" encoding="UTF-8"?>\\n' +
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + vx + ' ' + vy + ' ' + vw + ' ' + vh + '" width="' + vw + '" height="' + vh + '">\\n' +
      '<style>' + style + '\\nsvg{background:#1e1e1e;color:#d4d4d4;font-family:Segoe UI,sans-serif;}</style>\\n' +
      '<rect x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '" fill="#1e1e1e"/>\\n' +
      cloned.outerHTML + '\\n</svg>';
    vscode.postMessage({ type: 'exportSvg', content: out });
  });

  // Search box
  searchInput.addEventListener('input', () => runSearch(searchInput.value, false));
  searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && matches.length > 0) {
      activeMatchIdx = (activeMatchIdx + (e.shiftKey ? -1 : 1) + matches.length) % matches.length;
      matchInfo.textContent = (activeMatchIdx + 1) + '/' + matches.length;
      selectedPath = matches[activeMatchIdx]._path;
      render();
      centerOnNode(matches[activeMatchIdx]);
    }
  });

  // Pan & Zoom interactions
  let dragging = false;
  let startX = 0, startY = 0;
  viewport.addEventListener('mousedown', (e) => {
    if (e.button !== 0) return;
    dragging = true;
    startX = e.clientX - tx;
    startY = e.clientY - ty;
    viewport.classList.add('panning');
  });
  window.addEventListener('mousemove', (e) => {
    if (!dragging) return;
    tx = e.clientX - startX;
    ty = e.clientY - startY;
    applyTransform();
  });
  window.addEventListener('mouseup', () => {
    dragging = false;
    viewport.classList.remove('panning');
  });
  viewport.addEventListener('dblclick', (e) => {
    if (e.target === viewport || e.target === svg) fitView();
  });
  viewport.addEventListener('wheel', (e) => {
    e.preventDefault();
    const vr = viewport.getBoundingClientRect();
    const mx = e.clientX - vr.left;
    const my = e.clientY - vr.top;
    const factor = e.deltaY < 0 ? 1.12 : 0.89;
    const nextScale = Math.max(0.12, Math.min(3.5, scale * factor));
    const ratio = nextScale / scale;
    tx = mx - (mx - tx) * ratio;
    ty = my - (my - ty) * ratio;
    scale = nextScale;
    applyTransform();
  }, { passive: false });

  window.addEventListener('message', (event) => {
    const msg = event.data;
    if (msg && msg.type === 'update') {
      loadData(msg.payload, msg.fileName, false);
    }
  });

  // Initial load: if multiple modules exist, start with modules collapsed for readability!
  loadData(payload, null, false);
  if (payload && payload.stats && payload.stats.modules > 1) {
    foldModules();
  } else {
    requestAnimationFrame(fitView);
  }
})();
</script>
</body>
</html>`;
}

module.exports = { buildParseTreeHtml };

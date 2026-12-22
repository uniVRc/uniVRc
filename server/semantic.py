"""Semantic analyzer (Name Checking & Type Checking) for uniVRc (.vr) source files.

Runs directly on the ANTLR4 parse tree produced by PseudoSynthUniVRcParser so
diagnostics carry exact line/column spans with zero external dependencies.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


@dataclass
class _TypeInfo:
    kind: str  # "int" | "bool" | "unsigned" | "signed" | "unknown"
    width: Optional[int] = None
    array_size: Optional[int] = None
    is_const: bool = False
    const_val: Optional[int] = None

    @property
    def is_array(self) -> bool:
        return self.array_size is not None

    @property
    def is_bool(self) -> bool:
        return not self.is_array and self.kind == "bool"

    @property
    def is_numeric(self) -> bool:
        return not self.is_array and self.kind in ("int", "unsigned", "signed")

    @property
    def is_unknown(self) -> bool:
        return self.kind == "unknown"

    def effective_width(self) -> Optional[int]:
        if self.is_array:
            return None
        if self.kind == "bool":
            return 1
        return self.width

    def fmt(self) -> str:
        base = self.kind if self.width is None else f"{self.kind}<{self.width}>"
        return f"{base}[{self.array_size}]" if self.array_size is not None else base


@dataclass
class _Symbol:
    name: str
    role: str  # "in_port" | "out_port" | "var" | "loop_var"
    type_info: _TypeInfo
    line: int
    column: int
    end_line: int
    end_column: int
    read: bool = False
    assigned: bool = False


def _token_span(tok) -> Tuple[int, int, int, int]:
    if tok is None:
        return 1, 1, 1, 2
    line = tok.line
    col = tok.column + 1
    length = len(tok.text) if tok.text else 1
    return line, col, line, col + max(1, length)


def _ctx_span(ctx) -> Tuple[int, int, int, int]:
    st = getattr(ctx, "start", None)
    sp = getattr(ctx, "stop", None) or st
    if st is None:
        return 1, 1, 1, 2
    sl = st.line
    sc = st.column + 1
    el = sp.line if sp else sl
    slen = len(sp.text) if (sp and sp.text) else 1
    ec = (sp.column + 1 + slen) if sp else sc + 1
    return sl, sc, el, ec


def _is_bool_lit_zero_or_one(ti: _TypeInfo) -> bool:
    return ti.is_const and ti.const_val in (0, 1)


def _eval_const_expr(ctx, parser_cls) -> Optional[int]:
    """Best-effort constant integer evaluation for bounds & slice checks."""
    if ctx is None:
        return None
    if isinstance(ctx, parser_cls.NumExprContext):
        return int(ctx.numLit().getText())
    if isinstance(ctx, parser_cls.BoolLitExprContext):
        return 1 if ctx.TRUE() else 0
    if isinstance(ctx, parser_cls.ParenExprContext):
        return _eval_const_expr(ctx.expr(), parser_cls)
    if isinstance(ctx, parser_cls.IdxParenExprContext):
        return _eval_const_expr(ctx.indexExpr(), parser_cls)
    if isinstance(ctx, parser_cls.PostfixExprRuleContext):
        return _eval_const_expr(ctx.postfixExpr(), parser_cls)
    if isinstance(ctx, parser_cls.IdxPostfixExprContext):
        return _eval_const_expr(ctx.postfixExpr(), parser_cls)
    if isinstance(ctx, parser_cls.AtomExprContext):
        return _eval_const_expr(ctx.atom(), parser_cls)
    if isinstance(ctx, parser_cls.UnaryExprContext):
        v = _eval_const_expr(ctx.expr(), parser_cls)
        if v is None:
            return None
        op = ctx.getChild(0).getText()
        if op == "-":
            return -v
        if op == "+":
            return +v
        if op == "~":
            return ~v
        if op == "!":
            return 0 if v else 1
    if isinstance(
        ctx,
        (
            parser_cls.MulExprContext,
            parser_cls.AddExprContext,
            parser_cls.ShiftExprContext,
            parser_cls.IdxMulExprContext,
            parser_cls.IdxAddExprContext,
            parser_cls.IdxShiftExprContext,
        ),
    ):
        lv = _eval_const_expr(ctx.getChild(0), parser_cls)
        rv = _eval_const_expr(ctx.getChild(2), parser_cls)
        if lv is None or rv is None:
            return None
        op = ctx.getChild(1).getText()
        if op == "+":
            return lv + rv
        if op == "-":
            return lv - rv
        if op == "*":
            return lv * rv
        if op == "/" and rv != 0:
            return lv // rv
        if op == "%" and rv != 0:
            return lv % rv
        if op == "<<" and rv >= 0:
            return lv << rv
        if op == ">>" and rv >= 0:
            return lv >> rv
    return None


def analyze_semantics(root_ctx, parser_cls) -> List[dict]:
    """Perform full name checking and type checking on a parsed uniVRc Program tree."""
    diagnostics: List[dict] = []

    def emit(severity: str, category: str, span: Tuple[int, int, int, int], message: str):
        sl, sc, el, ec = span
        diagnostics.append(
            {
                "line": sl,
                "column": sc,
                "endLine": el,
                "endColumn": ec,
                "message": f"[uniVRc] {category}: {message}",
                "severity": severity,
            }
        )

    def err_name(span, msg):
        emit("error", "Name Error", span, msg)

    def err_type(span, msg):
        emit("error", "Type Error", span, msg)

    def warn(span, msg):
        emit("warning", "Semantic Warning", span, msg)

    def parse_type_desc(td_ctx) -> _TypeInfo:
        if td_ctx is None:
            return _TypeInfo("unknown")
        if td_ctx.INT():
            return _TypeInfo("int")
        if td_ctx.BOOL():
            return _TypeInfo("bool")
        width = int(td_ctx.POS_INT().getText()) if td_ctx.POS_INT() else None
        if td_ctx.UNSIGNED():
            return _TypeInfo("unsigned", width=width)
        return _TypeInfo("signed", width=width)

    def parse_array_dim(ad_ctx) -> Optional[int]:
        if ad_ctx is not None and ad_ctx.POS_INT():
            return int(ad_ctx.POS_INT().getText())
        return None

    class ModuleChecker:
        def __init__(self, module_names: Dict[str, Tuple[int, int, int, int]]):
            self.module_names = module_names
            self.scopes: List[Dict[str, _Symbol]] = []
            self.all_locals: List[_Symbol] = []
            self.out_ports: List[_Symbol] = []

        def push_scope(self):
            self.scopes.append({})

        def pop_scope(self):
            self.scopes.pop()

        def lookup(self, name: str) -> Optional[_Symbol]:
            for sc in reversed(self.scopes):
                if name in sc:
                    return sc[name]
            return None

        def declare(self, sym: _Symbol, *, allow_shadow_outer: bool = False):
            cur = self.scopes[-1]
            if sym.name in cur:
                err_name(
                    (sym.line, sym.column, sym.end_line, sym.end_column),
                    f"Redeclaration of '{sym.name}' in the same scope (already declared at line {cur[sym.name].line}).",
                )
                return
            if not allow_shadow_outer:
                outer = self.lookup(sym.name)
                if outer is not None:
                    err_name(
                        (sym.line, sym.column, sym.end_line, sym.end_column),
                        f"'{sym.name}' is already declared at line {outer.line}.",
                    )
                    return
            cur[sym.name] = sym
            if sym.role == "var":
                self.all_locals.append(sym)
            elif sym.role == "out_port":
                self.out_ports.append(sym)

        def check_module(self, m_ctx):
            self.push_scope()
            if m_ctx.portList():
                for p_ctx in m_ctx.portList().portDecl():
                    direction = p_ctx.portDir().getText()
                    id_tok = p_ctx.ID().getSymbol()
                    ti = parse_type_desc(p_ctx.typeDesc())
                    ti.array_size = parse_array_dim(p_ctx.arrayDim())
                    sl, sc, el, ec = _token_span(id_tok)
                    role = "in_port" if direction == "in" else "out_port"
                    self.declare(_Symbol(id_tok.text, role, ti, sl, sc, el, ec))

            for s_ctx in m_ctx.statement():
                self.check_stmt(s_ctx)

            for out_sym in self.out_ports:
                if not out_sym.assigned:
                    warn(
                        (out_sym.line, out_sym.column, out_sym.end_line, out_sym.end_column),
                        f"Output port '{out_sym.name}' is never assigned.",
                    )

            for loc_sym in self.all_locals:
                if not loc_sym.read and not loc_sym.assigned:
                    warn(
                        (loc_sym.line, loc_sym.column, loc_sym.end_line, loc_sym.end_column),
                        f"Unused local variable '{loc_sym.name}'.",
                    )
            self.pop_scope()

        def check_assign_compat(self, dst: _TypeInfo, src: _TypeInfo, span: Tuple[int, int, int, int], context_label: str):
            if dst.is_unknown or src.is_unknown:
                return
            if dst.is_array != src.is_array:
                err_type(span, f"Cannot assign {src.fmt()} to {dst.fmt()} ({context_label}).")
                return
            if dst.is_array and src.is_array:
                if dst.array_size != src.array_size:
                    err_type(span, f"Array size mismatch: cannot assign {src.fmt()} to {dst.fmt()}.")
                return
            if dst.is_bool and not src.is_bool and not _is_bool_lit_zero_or_one(src) and src.effective_width() != 1:
                err_type(span, f"Cannot assign non-bool type '{src.fmt()}' to 'bool' ({context_label}).")
                return
            if dst.is_numeric and src.is_bool and dst.effective_width() != 1:
                err_type(span, f"Cannot assign 'bool' to numeric type '{dst.fmt()}' ({context_label}).")
                return
            # Warn when an explicit constant integer exceeds the target unsigned/signed width
            if dst.width is not None and src.is_const and src.const_val is not None:
                if dst.kind == "unsigned":
                    max_val = (1 << dst.width) - 1
                    if src.const_val < 0 or src.const_val > max_val:
                        warn(
                            span,
                            f"Constant {src.const_val} does not fit in '{dst.fmt()}' (0..{max_val}).",
                        )
                elif dst.kind == "signed":
                    min_val = -(1 << (dst.width - 1))
                    max_val = (1 << (dst.width - 1)) - 1
                    if src.const_val < min_val or src.const_val > max_val:
                        warn(
                            span,
                            f"Constant {src.const_val} does not fit in '{dst.fmt()}' ({min_val}..{max_val}).",
                        )
            # Warn on explicit width truncation (e.g. assigning 16-bit concat to 8-bit signal)
            dw = dst.effective_width()
            sw = src.effective_width()
            if dw is not None and sw is not None and sw > dw and not src.is_const:
                warn(
                    span,
                    f"Possible truncation: assigning {sw}-bit '{src.fmt()}' to {dw}-bit '{dst.fmt()}'.",
                )

        def check_stmt(self, s_ctx):
            if s_ctx.varDecl():
                self.check_var_decl(s_ctx.varDecl())
            elif s_ctx.assignStmt():
                self.check_assign(s_ctx.assignStmt())
            elif s_ctx.augAssignStmt():
                self.check_aug_assign(s_ctx.augAssignStmt())
            elif s_ctx.incDecStmt():
                self.check_inc_dec(s_ctx.incDecStmt())
            elif s_ctx.ifStmt():
                self.check_if(s_ctx.ifStmt())
            elif s_ctx.switchStmt():
                self.check_switch(s_ctx.switchStmt())
            elif s_ctx.forStmt():
                self.check_for(s_ctx.forStmt())
            elif s_ctx.whileStmt():
                self.check_while(s_ctx.whileStmt())

        def check_var_decl(self, ctx):
            id_tok = ctx.ID().getSymbol()
            ti = parse_type_desc(ctx.typeDesc())
            ti.array_size = parse_array_dim(ctx.arrayDim())
            sl, sc, el, ec = _token_span(id_tok)
            sym = _Symbol(id_tok.text, "var", ti, sl, sc, el, ec)
            if ctx.expr():
                rhs_ti = self.check_expr(ctx.expr())
                self.check_assign_compat(ti, rhs_ti, _ctx_span(ctx.expr()), f"initializer of '{id_tok.text}'")
                sym.assigned = True
            self.declare(sym)

        def _check_scalar_lvalue(self, ctx, *, for_aug_or_inc: bool = False) -> Optional[_TypeInfo]:
            id_tok = ctx.ID().getSymbol()
            name = id_tok.text
            span = _token_span(id_tok)
            sym = self.lookup(name)
            if sym is None:
                if name in self.module_names:
                    err_name(span, f"'{name}' is a module name and cannot be assigned to.")
                else:
                    err_name(span, f"Undeclared identifier '{name}'.")
                return None

            if sym.role == "in_port":
                err_name(span, f"Cannot assign to input port '{name}'.")
            sym.assigned = True
            if for_aug_or_inc:
                sym.read = True

            idxs = ctx.indexExpr()
            if not idxs:
                if for_aug_or_inc and sym.type_info.is_array:
                    err_type(span, f"Cannot apply compound/inc-dec operator directly to array '{name}'.")
                if for_aug_or_inc and sym.type_info.is_bool:
                    err_type(span, f"Cannot apply arithmetic compound/inc-dec operator to bool '{name}'.")
                return sym.type_info

            if len(idxs) == 1:
                idx_ti = self.check_expr(idxs[0])
                idx_span = _ctx_span(idxs[0])
                if idx_ti.is_bool or idx_ti.is_array:
                    err_type(idx_span, f"Index expression must be numeric, got '{idx_ti.fmt()}'.")
                idx_val = _eval_const_expr(idxs[0], parser_cls)
                if sym.type_info.is_array:
                    if idx_val is not None and (idx_val < 0 or idx_val >= sym.type_info.array_size):
                        err_type(
                            idx_span,
                            f"Array index {idx_val} out of bounds for '{name}[{sym.type_info.array_size}]' (valid: 0..{sym.type_info.array_size - 1}).",
                        )
                    return _TypeInfo(sym.type_info.kind, width=sym.type_info.width)
                if sym.type_info.is_bool:
                    err_type(span, f"Cannot bit-index bool variable '{name}'.")
                    return _TypeInfo("unknown")
                if idx_val is not None and sym.type_info.width is not None and (idx_val < 0 or idx_val >= sym.type_info.width):
                    err_type(
                        idx_span,
                        f"Bit index {idx_val} out of range for '{sym.type_info.fmt()}' (valid: 0..{sym.type_info.width - 1}).",
                    )
                return _TypeInfo("unsigned", width=1)

            # Slice target: name[hi:lo]
            hi_ti = self.check_expr(idxs[0])
            lo_ti = self.check_expr(idxs[1])
            if hi_ti.is_bool or hi_ti.is_array:
                err_type(_ctx_span(idxs[0]), f"Slice high bound must be numeric, got '{hi_ti.fmt()}'.")
            if lo_ti.is_bool or lo_ti.is_array:
                err_type(_ctx_span(idxs[1]), f"Slice low bound must be numeric, got '{lo_ti.fmt()}'.")
            if sym.type_info.is_array or sym.type_info.is_bool:
                err_type(span, f"Cannot bit-slice '{sym.type_info.fmt()}' variable '{name}'.")
                return _TypeInfo("unknown")
            hi_v = _eval_const_expr(idxs[0], parser_cls)
            lo_v = _eval_const_expr(idxs[1], parser_cls)
            if hi_v is not None and lo_v is not None:
                if hi_v < lo_v:
                    err_type(_ctx_span(ctx), f"Invalid bit-slice [{hi_v}:{lo_v}]: high bound must be >= low bound.")
                    return _TypeInfo("unknown")
                if sym.type_info.width is not None and hi_v >= sym.type_info.width:
                    err_type(
                        _ctx_span(idxs[0]),
                        f"Slice high bound {hi_v} out of range for '{sym.type_info.fmt()}' (valid: 0..{sym.type_info.width - 1}).",
                    )
                return _TypeInfo("unsigned", width=(hi_v - lo_v + 1))
            return _TypeInfo("unsigned")

        def _check_lvalue(self, ctx) -> Optional[_TypeInfo]:
            if ctx.scalarLvalue():
                return self._check_scalar_lvalue(ctx.scalarLvalue(), for_aug_or_inc=False)
            # ConcatLValue: ${lv1, lv2, ...}
            total_w = 0
            all_known_w = True
            for sub in ctx.lvalueList().lvalue():
                sub_ti = self._check_lvalue(sub)
                if sub_ti is None or sub_ti.is_unknown:
                    all_known_w = False
                    continue
                if sub_ti.is_array:
                    err_type(_ctx_span(sub), f"Cannot unpack array '{sub_ti.fmt()}' in concatenation target.")
                    all_known_w = False
                    continue
                sw = sub_ti.effective_width()
                if sw is None:
                    all_known_w = False
                else:
                    total_w += sw
            return _TypeInfo("unsigned", width=total_w if all_known_w else None)

        def check_assign(self, ctx):
            lhs_ti = self._check_lvalue(ctx.lvalue())
            rhs_ti = self.check_expr(ctx.expr())
            if lhs_ti is not None:
                self.check_assign_compat(lhs_ti, rhs_ti, _ctx_span(ctx), "assignment")

        def check_aug_assign(self, ctx):
            lhs_ti = self._check_scalar_lvalue(ctx.scalarLvalue(), for_aug_or_inc=True)
            rhs_ti = self.check_expr(ctx.expr())
            if rhs_ti.is_bool or rhs_ti.is_array:
                err_type(_ctx_span(ctx.expr()), f"Right-hand side of '{ctx.AUGOP().getText()}' must be numeric, got '{rhs_ti.fmt()}'.")
            if lhs_ti is not None and lhs_ti.is_unknown:
                return

        def check_inc_dec(self, ctx):
            self._check_scalar_lvalue(ctx.scalarLvalue(), for_aug_or_inc=True)

        def check_if(self, ctx):
            exprs = ctx.expr()
            if exprs:
                cond_ti = self.check_expr(exprs[0])
                if cond_ti.is_array:
                    err_type(_ctx_span(exprs[0]), f"Condition cannot be an array ('{cond_ti.fmt()}').")
            blocks = []
            cur = None
            for child in ctx.children:
                txt = child.getText()
                if txt == "{":
                    cur = []
                elif txt == "}":
                    blocks.append(cur)
                    cur = None
                elif cur is not None and isinstance(child, parser_cls.StatementContext):
                    cur.append(child)
            if blocks:
                self.push_scope()
                for s in blocks[0]:
                    self.check_stmt(s)
                self.pop_scope()
            elif_count = len(ctx.ELIF())
            for i in range(elif_count):
                if 1 + i < len(exprs):
                    ec_ti = self.check_expr(exprs[1 + i])
                    if ec_ti.is_array:
                        err_type(_ctx_span(exprs[1 + i]), f"Condition cannot be an array ('{ec_ti.fmt()}').")
                if 1 + i < len(blocks):
                    self.push_scope()
                    for s in blocks[1 + i]:
                        self.check_stmt(s)
                    self.pop_scope()
            if ctx.ELSE() and (1 + elif_count) < len(blocks):
                self.push_scope()
                for s in blocks[1 + elif_count]:
                    self.check_stmt(s)
                self.pop_scope()

        def check_switch(self, ctx):
            sel_ti = self.check_expr(ctx.expr())
            if sel_ti.is_array:
                err_type(_ctx_span(ctx.expr()), f"switch expression cannot be an array ('{sel_ti.fmt()}').")
            for c_ctx in ctx.caseClause():
                for v_ctx in c_ctx.exprList().expr():
                    v_ti = self.check_expr(v_ctx)
                    if v_ti.is_array:
                        err_type(_ctx_span(v_ctx), f"case value cannot be an array ('{v_ti.fmt()}').")
                    elif sel_ti.is_bool and not v_ti.is_bool and not _is_bool_lit_zero_or_one(v_ti):
                        err_type(_ctx_span(v_ctx), f"case value '{v_ti.fmt()}' is incompatible with bool switch selector.")
                self.push_scope()
                for s in c_ctx.statement():
                    self.check_stmt(s)
                self.pop_scope()
            if ctx.defaultClause():
                self.push_scope()
                for s in ctx.defaultClause().statement():
                    self.check_stmt(s)
                self.pop_scope()

        def check_for(self, ctx):
            if isinstance(ctx, parser_cls.ForRangeStmtContext):
                s_val = int(ctx.numLit(0).getText())
                e_val = int(ctx.numLit(1).getText())
                if s_val >= e_val:
                    warn(_ctx_span(ctx), f"Range loop ({s_val}, {e_val}) executes 0 times (start >= end).")
                id_tok = ctx.ID().getSymbol()
                sl, sc, el, ec = _token_span(id_tok)
                self.push_scope()
                self.declare(
                    _Symbol(id_tok.text, "loop_var", _TypeInfo("int"), sl, sc, el, ec, assigned=True),
                    allow_shadow_outer=True,
                )
                for s in ctx.statement():
                    self.check_stmt(s)
                self.pop_scope()
            else:
                self.push_scope()
                if ctx.forInit():
                    fi = ctx.forInit()
                    if fi.varDecl():
                        self.check_var_decl(fi.varDecl())
                    elif fi.assignStmt():
                        self.check_assign(fi.assignStmt())
                if ctx.expr():
                    cond_ti = self.check_expr(ctx.expr())
                    if cond_ti.is_array:
                        err_type(_ctx_span(ctx.expr()), f"Loop condition cannot be an array ('{cond_ti.fmt()}').")
                if ctx.forStep():
                    fs = ctx.forStep()
                    if fs.incDecStmt():
                        self.check_inc_dec(fs.incDecStmt())
                    elif fs.augAssignStmt():
                        self.check_aug_assign(fs.augAssignStmt())
                    elif fs.assignStmt():
                        self.check_assign(fs.assignStmt())
                for s in ctx.statement():
                    self.check_stmt(s)
                self.pop_scope()

        def check_while(self, ctx):
            cond_ti = self.check_expr(ctx.expr())
            if cond_ti.is_array:
                err_type(_ctx_span(ctx.expr()), f"while condition cannot be an array ('{cond_ti.fmt()}').")
            self.push_scope()
            for s in ctx.statement():
                self.check_stmt(s)
            self.pop_scope()

        def check_expr(self, ctx) -> _TypeInfo:
            if ctx is None:
                return _TypeInfo("unknown")

            if isinstance(ctx, parser_cls.NumExprContext):
                val = int(ctx.numLit().getText())
                return _TypeInfo("int", is_const=True, const_val=val)

            if isinstance(ctx, parser_cls.BoolLitExprContext):
                return _TypeInfo("bool", width=1, is_const=True, const_val=(1 if ctx.TRUE() else 0))

            if isinstance(ctx, parser_cls.IdExprContext):
                id_tok = ctx.ID().getSymbol()
                name = id_tok.text
                sym = self.lookup(name)
                if sym is None:
                    span = _token_span(id_tok)
                    if name in self.module_names:
                        err_name(span, f"'{name}' is a module name and cannot be used as a value.")
                    else:
                        err_name(span, f"Undeclared identifier '{name}'.")
                    return _TypeInfo("unknown")
                sym.read = True
                return sym.type_info

            if isinstance(ctx, parser_cls.ParenExprContext):
                return self.check_expr(ctx.expr())

            if isinstance(ctx, parser_cls.IdxParenExprContext):
                return self.check_expr(ctx.indexExpr())

            if isinstance(ctx, parser_cls.PostfixExprRuleContext):
                return self.check_expr(ctx.postfixExpr())

            if isinstance(ctx, parser_cls.IdxPostfixExprContext):
                return self.check_expr(ctx.postfixExpr())

            if isinstance(ctx, parser_cls.AtomExprContext):
                return self.check_expr(ctx.atom())

            if isinstance(ctx, parser_cls.ConcatExprRuleContext):
                return self.check_expr(ctx.concatExpr())

            if isinstance(ctx, parser_cls.BuiltinExprContext):
                return self.check_expr(ctx.builtinCall())

            if isinstance(ctx, parser_cls.UnaryExprContext):
                op = ctx.getChild(0).getText()
                ti = self.check_expr(ctx.expr())
                if ti.is_unknown:
                    return _TypeInfo("bool" if op == "!" else "unknown")
                if ti.is_array:
                    err_type(_ctx_span(ctx), f"Cannot apply unary '{op}' to array '{ti.fmt()}'.")
                    return _TypeInfo("unknown")
                if op == "!":
                    return _TypeInfo("bool", width=1)
                if ti.is_bool:
                    err_type(_ctx_span(ctx), f"Cannot apply unary '{op}' to bool (use '!' for logical negation).")
                    return _TypeInfo("unknown")
                cv = _eval_const_expr(ctx, parser_cls)
                return _TypeInfo(ti.kind, width=ti.width, is_const=(cv is not None), const_val=cv)

            if isinstance(
                ctx,
                (
                    parser_cls.MulExprContext,
                    parser_cls.AddExprContext,
                    parser_cls.ShiftExprContext,
                    parser_cls.RelExprContext,
                    parser_cls.EqExprContext,
                    parser_cls.BitAndExprContext,
                    parser_cls.BitXorExprContext,
                    parser_cls.BitOrExprContext,
                    parser_cls.LogicAndExprContext,
                    parser_cls.LogicOrExprContext,
                    parser_cls.IdxMulExprContext,
                    parser_cls.IdxAddExprContext,
                    parser_cls.IdxShiftExprContext,
                ),
            ):
                op = ctx.getChild(1).getText()
                lt = self.check_expr(ctx.getChild(0))
                rt = self.check_expr(ctx.getChild(2))
                span = _ctx_span(ctx)
                if lt.is_array or rt.is_array:
                    err_type(span, f"Operator '{op}' cannot be applied to unindexed array.")
                    return _TypeInfo("unknown")
                if op in ("&&", "||"):
                    return _TypeInfo("bool", width=1)
                if op in ("==", "!="):
                    return _TypeInfo("bool", width=1)
                if op in ("<", "<=", ">", ">="):
                    if lt.is_bool or rt.is_bool:
                        err_type(span, f"Relational operator '{op}' cannot be applied to bool.")
                    return _TypeInfo("bool", width=1)
                # Arithmetic, shift, bitwise require numeric operands
                if lt.is_bool or rt.is_bool:
                    err_type(
                        span,
                        f"Operator '{op}' requires numeric operands, got '{lt.fmt()}' and '{rt.fmt()}'.",
                    )
                    return _TypeInfo("unknown")
                if op in ("/", "%"):
                    rv = _eval_const_expr(ctx.getChild(2), parser_cls)
                    if rv == 0:
                        err_type(_ctx_span(ctx.getChild(2)), f"Division/modulo by zero.")
                cv = _eval_const_expr(ctx, parser_cls)
                return _TypeInfo("int", is_const=(cv is not None), const_val=cv)

            if isinstance(ctx, parser_cls.TernaryExprContext):
                ct = self.check_expr(ctx.expr(0))
                tt = self.check_expr(ctx.expr(1))
                ft = self.check_expr(ctx.expr(2))
                if ct.is_array:
                    err_type(_ctx_span(ctx.expr(0)), "Ternary condition cannot be an array.")
                if tt.is_array != ft.is_array:
                    err_type(_ctx_span(ctx), f"Ternary branches mismatch: '{tt.fmt()}' vs '{ft.fmt()}'.")
                    return _TypeInfo("unknown")
                if tt.is_bool and not ft.is_bool and not _is_bool_lit_zero_or_one(ft):
                    err_type(_ctx_span(ctx), f"Ternary branches mismatch: '{tt.fmt()}' vs '{ft.fmt()}'.")
                    return _TypeInfo("unknown")
                if ft.is_bool and not tt.is_bool and not _is_bool_lit_zero_or_one(tt):
                    err_type(_ctx_span(ctx), f"Ternary branches mismatch: '{tt.fmt()}' vs '{ft.fmt()}'.")
                    return _TypeInfo("unknown")
                if tt.is_bool or ft.is_bool:
                    return _TypeInfo("bool", width=1)
                if _is_bool_lit_zero_or_one(tt) and _is_bool_lit_zero_or_one(ft):
                    return _TypeInfo("int", width=1)
                return _TypeInfo(tt.kind if not tt.is_unknown else ft.kind)

            if isinstance(ctx, parser_cls.ArrayIndexExprContext):
                base_ti = self.check_expr(ctx.atom())
                idx_ti = self.check_expr(ctx.indexExpr())
                idx_val = _eval_const_expr(ctx.indexExpr(), parser_cls)
                if idx_ti.is_bool or idx_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr()), f"Index must be numeric, got '{idx_ti.fmt()}'.")
                if base_ti.is_unknown:
                    return _TypeInfo("unknown")
                if base_ti.is_array:
                    if idx_val is not None and (idx_val < 0 or idx_val >= base_ti.array_size):
                        err_type(
                            _ctx_span(ctx.indexExpr()),
                            f"Array index {idx_val} out of bounds for '{base_ti.fmt()}' (valid: 0..{base_ti.array_size - 1}).",
                        )
                    return _TypeInfo(base_ti.kind, width=base_ti.width)
                if base_ti.is_bool:
                    err_type(_ctx_span(ctx), "Cannot bit-index a bool value.")
                    return _TypeInfo("unknown")
                if idx_val is not None and base_ti.width is not None and (idx_val < 0 or idx_val >= base_ti.width):
                    err_type(
                        _ctx_span(ctx.indexExpr()),
                        f"Bit index {idx_val} out of range for '{base_ti.fmt()}' (valid: 0..{base_ti.width - 1}).",
                    )
                return _TypeInfo("unsigned", width=1)

            if isinstance(ctx, parser_cls.SliceExprContext):
                base_ti = self.check_expr(ctx.atom())
                hi_ti = self.check_expr(ctx.indexExpr(0))
                lo_ti = self.check_expr(ctx.indexExpr(1))
                if hi_ti.is_bool or hi_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr(0)), f"Slice high bound must be numeric, got '{hi_ti.fmt()}'.")
                if lo_ti.is_bool or lo_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr(1)), f"Slice low bound must be numeric, got '{lo_ti.fmt()}'.")
                if base_ti.is_unknown:
                    return _TypeInfo("unsigned")
                if base_ti.is_array or base_ti.is_bool:
                    err_type(_ctx_span(ctx), f"Cannot bit-slice '{base_ti.fmt()}'.")
                    return _TypeInfo("unknown")
                hi_v = _eval_const_expr(ctx.indexExpr(0), parser_cls)
                lo_v = _eval_const_expr(ctx.indexExpr(1), parser_cls)
                if hi_v is not None and lo_v is not None:
                    if hi_v < lo_v:
                        err_type(_ctx_span(ctx), f"Invalid bit-slice [{hi_v}:{lo_v}]: high bound must be >= low bound.")
                        return _TypeInfo("unknown")
                    if base_ti.width is not None and hi_v >= base_ti.width:
                        err_type(
                            _ctx_span(ctx.indexExpr(0)),
                            f"Slice high bound {hi_v} out of range for '{base_ti.fmt()}' (valid: 0..{base_ti.width - 1}).",
                        )
                    return _TypeInfo("unsigned", width=(hi_v - lo_v + 1))
                return _TypeInfo("unsigned")

            if isinstance(ctx, parser_cls.ArrayElemSliceExprContext):
                base_ti = self.check_expr(ctx.atom())
                idx_ti = self.check_expr(ctx.indexExpr(0))
                hi_ti = self.check_expr(ctx.indexExpr(1))
                lo_ti = self.check_expr(ctx.indexExpr(2))
                if idx_ti.is_bool or idx_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr(0)), f"Array index must be numeric, got '{idx_ti.fmt()}'.")
                if hi_ti.is_bool or hi_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr(1)), f"Slice high bound must be numeric, got '{hi_ti.fmt()}'.")
                if lo_ti.is_bool or lo_ti.is_array:
                    err_type(_ctx_span(ctx.indexExpr(2)), f"Slice low bound must be numeric, got '{lo_ti.fmt()}'.")
                if base_ti.is_unknown:
                    return _TypeInfo("unsigned")
                if not base_ti.is_array:
                    err_type(_ctx_span(ctx), f"Element slicing 'arr[i][hi:lo]' requires an array, got '{base_ti.fmt()}'.")
                    return _TypeInfo("unknown")
                idx_v = _eval_const_expr(ctx.indexExpr(0), parser_cls)
                if idx_v is not None and (idx_v < 0 or idx_v >= base_ti.array_size):
                    err_type(
                        _ctx_span(ctx.indexExpr(0)),
                        f"Array index {idx_v} out of bounds for '{base_ti.fmt()}' (valid: 0..{base_ti.array_size - 1}).",
                    )
                hi_v = _eval_const_expr(ctx.indexExpr(1), parser_cls)
                lo_v = _eval_const_expr(ctx.indexExpr(2), parser_cls)
                if hi_v is not None and lo_v is not None:
                    if hi_v < lo_v:
                        err_type(_ctx_span(ctx), f"Invalid bit-slice [{hi_v}:{lo_v}]: high bound must be >= low bound.")
                        return _TypeInfo("unknown")
                    if base_ti.width is not None and hi_v >= base_ti.width:
                        err_type(
                            _ctx_span(ctx.indexExpr(1)),
                            f"Slice high bound {hi_v} out of range for element width {base_ti.width} (valid: 0..{base_ti.width - 1}).",
                        )
                    return _TypeInfo("unsigned", width=(hi_v - lo_v + 1))
                return _TypeInfo("unsigned")

            if isinstance(ctx, parser_cls.ConcatListContext):
                total_w = 0
                all_known = True
                for e_ctx in ctx.exprList().expr():
                    et = self.check_expr(e_ctx)
                    if et.is_array:
                        err_type(_ctx_span(e_ctx), f"Cannot concatenate array '{et.fmt()}'.")
                        all_known = False
                        continue
                    ew = et.effective_width()
                    if ew is None:
                        all_known = False
                    else:
                        total_w += ew
                return _TypeInfo("unsigned", width=total_w if all_known else None)

            if isinstance(ctx, parser_cls.ConcatRepContext):
                vt = self.check_expr(ctx.expr())
                if vt.is_array:
                    err_type(_ctx_span(ctx.expr()), f"Cannot replicate array '{vt.fmt()}'.")
                    return _TypeInfo("unknown")
                if ctx.ID():
                    cnt_tok = ctx.ID().getSymbol()
                    sym = self.lookup(cnt_tok.text)
                    if sym is None:
                        err_name(_token_span(cnt_tok), f"Undeclared replication count '{cnt_tok.text}'.")
                    else:
                        sym.read = True
                        if sym.type_info.is_bool or sym.type_info.is_array:
                            err_type(_token_span(cnt_tok), f"Replication count must be numeric, got '{sym.type_info.fmt()}'.")
                    return _TypeInfo("unsigned")
                count = int(ctx.POS_INT().getText())
                vw = vt.effective_width()
                return _TypeInfo("unsigned", width=(count * vw if vw is not None else None))

            if isinstance(ctx, parser_cls.MinMaxCallContext):
                lt = self.check_expr(ctx.expr(0))
                rt = self.check_expr(ctx.expr(1))
                fn = ctx.getChild(0).getText()
                if lt.is_bool or lt.is_array or rt.is_bool or rt.is_array:
                    err_type(_ctx_span(ctx), f"Built-in '{fn}()' requires numeric arguments, got '{lt.fmt()}' and '{rt.fmt()}'.")
                    return _TypeInfo("unknown")
                return _TypeInfo("int")

            if isinstance(ctx, parser_cls.AbsCallContext):
                at = self.check_expr(ctx.expr())
                if at.is_bool or at.is_array:
                    err_type(_ctx_span(ctx), f"Built-in 'abs()' requires a numeric argument, got '{at.fmt()}'.")
                    return _TypeInfo("unknown")
                return _TypeInfo("int")

            return _TypeInfo("unknown")

    # Module-level pass: detect duplicate module names first
    module_names: Dict[str, Tuple[int, int, int, int]] = {}
    for m_ctx in root_ctx.moduleDef():
        if not m_ctx.ID():
            continue
        id_tok = m_ctx.ID().getSymbol()
        span = _token_span(id_tok)
        if id_tok.text in module_names:
            err_name(span, f"Duplicate @MODULE name '{id_tok.text}' (already declared at line {module_names[id_tok.text][0]}).")
        else:
            module_names[id_tok.text] = span

    # Per-module semantic checks
    for m_ctx in root_ctx.moduleDef():
        ModuleChecker(module_names).check_module(m_ctx)

    return diagnostics

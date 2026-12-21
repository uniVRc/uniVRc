# Generated from PseudoSynthUniVRc.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PseudoSynthUniVRcParser import PseudoSynthUniVRcParser
else:
    from PseudoSynthUniVRcParser import PseudoSynthUniVRcParser

# This class defines a complete generic visitor for a parse tree produced by PseudoSynthUniVRcParser.

class PseudoSynthUniVRcVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PseudoSynthUniVRcParser#program.
    def visitProgram(self, ctx:PseudoSynthUniVRcParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#moduleDef.
    def visitModuleDef(self, ctx:PseudoSynthUniVRcParser.ModuleDefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#portList.
    def visitPortList(self, ctx:PseudoSynthUniVRcParser.PortListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#portDecl.
    def visitPortDecl(self, ctx:PseudoSynthUniVRcParser.PortDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#portDir.
    def visitPortDir(self, ctx:PseudoSynthUniVRcParser.PortDirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#arrayDim.
    def visitArrayDim(self, ctx:PseudoSynthUniVRcParser.ArrayDimContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#statement.
    def visitStatement(self, ctx:PseudoSynthUniVRcParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#varDecl.
    def visitVarDecl(self, ctx:PseudoSynthUniVRcParser.VarDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#scalarLvalue.
    def visitScalarLvalue(self, ctx:PseudoSynthUniVRcParser.ScalarLvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#lvalue.
    def visitLvalue(self, ctx:PseudoSynthUniVRcParser.LvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#lvalueList.
    def visitLvalueList(self, ctx:PseudoSynthUniVRcParser.LvalueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#assignStmt.
    def visitAssignStmt(self, ctx:PseudoSynthUniVRcParser.AssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#augAssignStmt.
    def visitAugAssignStmt(self, ctx:PseudoSynthUniVRcParser.AugAssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#incDecStmt.
    def visitIncDecStmt(self, ctx:PseudoSynthUniVRcParser.IncDecStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ifStmt.
    def visitIfStmt(self, ctx:PseudoSynthUniVRcParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#switchStmt.
    def visitSwitchStmt(self, ctx:PseudoSynthUniVRcParser.SwitchStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#caseClause.
    def visitCaseClause(self, ctx:PseudoSynthUniVRcParser.CaseClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#defaultClause.
    def visitDefaultClause(self, ctx:PseudoSynthUniVRcParser.DefaultClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ForRangeStmt.
    def visitForRangeStmt(self, ctx:PseudoSynthUniVRcParser.ForRangeStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ForCStyleStmt.
    def visitForCStyleStmt(self, ctx:PseudoSynthUniVRcParser.ForCStyleStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#forInit.
    def visitForInit(self, ctx:PseudoSynthUniVRcParser.ForInitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#forStep.
    def visitForStep(self, ctx:PseudoSynthUniVRcParser.ForStepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#whileStmt.
    def visitWhileStmt(self, ctx:PseudoSynthUniVRcParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#typeDesc.
    def visitTypeDesc(self, ctx:PseudoSynthUniVRcParser.TypeDescContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#MulExpr.
    def visitMulExpr(self, ctx:PseudoSynthUniVRcParser.MulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#RelExpr.
    def visitRelExpr(self, ctx:PseudoSynthUniVRcParser.RelExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#AddExpr.
    def visitAddExpr(self, ctx:PseudoSynthUniVRcParser.AddExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#BitAndExpr.
    def visitBitAndExpr(self, ctx:PseudoSynthUniVRcParser.BitAndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#LogicAndExpr.
    def visitLogicAndExpr(self, ctx:PseudoSynthUniVRcParser.LogicAndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#BitOrExpr.
    def visitBitOrExpr(self, ctx:PseudoSynthUniVRcParser.BitOrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#UnaryExpr.
    def visitUnaryExpr(self, ctx:PseudoSynthUniVRcParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#PostfixExprRule.
    def visitPostfixExprRule(self, ctx:PseudoSynthUniVRcParser.PostfixExprRuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#EqExpr.
    def visitEqExpr(self, ctx:PseudoSynthUniVRcParser.EqExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#LogicOrExpr.
    def visitLogicOrExpr(self, ctx:PseudoSynthUniVRcParser.LogicOrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ShiftExpr.
    def visitShiftExpr(self, ctx:PseudoSynthUniVRcParser.ShiftExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#BitXorExpr.
    def visitBitXorExpr(self, ctx:PseudoSynthUniVRcParser.BitXorExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#TernaryExpr.
    def visitTernaryExpr(self, ctx:PseudoSynthUniVRcParser.TernaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdxPostfixExpr.
    def visitIdxPostfixExpr(self, ctx:PseudoSynthUniVRcParser.IdxPostfixExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdxParenExpr.
    def visitIdxParenExpr(self, ctx:PseudoSynthUniVRcParser.IdxParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdxAddExpr.
    def visitIdxAddExpr(self, ctx:PseudoSynthUniVRcParser.IdxAddExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdxMulExpr.
    def visitIdxMulExpr(self, ctx:PseudoSynthUniVRcParser.IdxMulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdxShiftExpr.
    def visitIdxShiftExpr(self, ctx:PseudoSynthUniVRcParser.IdxShiftExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ArrayElemSliceExpr.
    def visitArrayElemSliceExpr(self, ctx:PseudoSynthUniVRcParser.ArrayElemSliceExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#SliceExpr.
    def visitSliceExpr(self, ctx:PseudoSynthUniVRcParser.SliceExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ArrayIndexExpr.
    def visitArrayIndexExpr(self, ctx:PseudoSynthUniVRcParser.ArrayIndexExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#AtomExpr.
    def visitAtomExpr(self, ctx:PseudoSynthUniVRcParser.AtomExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ConcatExprRule.
    def visitConcatExprRule(self, ctx:PseudoSynthUniVRcParser.ConcatExprRuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#BuiltinExpr.
    def visitBuiltinExpr(self, ctx:PseudoSynthUniVRcParser.BuiltinExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ParenExpr.
    def visitParenExpr(self, ctx:PseudoSynthUniVRcParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#BoolLitExpr.
    def visitBoolLitExpr(self, ctx:PseudoSynthUniVRcParser.BoolLitExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#IdExpr.
    def visitIdExpr(self, ctx:PseudoSynthUniVRcParser.IdExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#NumExpr.
    def visitNumExpr(self, ctx:PseudoSynthUniVRcParser.NumExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#numLit.
    def visitNumLit(self, ctx:PseudoSynthUniVRcParser.NumLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ConcatList.
    def visitConcatList(self, ctx:PseudoSynthUniVRcParser.ConcatListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#ConcatRep.
    def visitConcatRep(self, ctx:PseudoSynthUniVRcParser.ConcatRepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#MinMaxCall.
    def visitMinMaxCall(self, ctx:PseudoSynthUniVRcParser.MinMaxCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#AbsCall.
    def visitAbsCall(self, ctx:PseudoSynthUniVRcParser.AbsCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoSynthUniVRcParser#exprList.
    def visitExprList(self, ctx:PseudoSynthUniVRcParser.ExprListContext):
        return self.visitChildren(ctx)



del PseudoSynthUniVRcParser
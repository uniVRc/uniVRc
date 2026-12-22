// =============================================================================
// PseudoSynthUniVRc.g4 — Lightweight Educational Grammar for CAD Course Students
// Designed for HLS Projects: CDFG Construction, ASAP/ALAP, FDS, SDC, & Binding
// =============================================================================
grammar PseudoSynthUniVRc;

// ==========================================
// Parser Rules
// ==========================================

program
    : moduleDef+ EOF
    ;

moduleDef
    : AT_MODULE ID LPAREN portList? RPAREN LBRACE statement* RBRACE
    ;

portList
    : portDecl (COMMA portDecl)*
    ;

portDecl
    : portDir typeDesc? ID arrayDim
    ;

portDir
    : IN
    | OUT
    ;

arrayDim
    : (LBRACK POS_INT RBRACK)?
    ;

statement
    : varDecl SEMI
    | assignStmt SEMI
    | augAssignStmt SEMI
    | incDecStmt SEMI
    | ifStmt
    | switchStmt
    | forStmt
    | whileStmt
    | SEMI
    ;

varDecl
    : typeDesc ID arrayDim (ASSIGN expr)?
    ;

scalarLvalue
    : ID (LBRACK indexExpr (COLON indexExpr)? RBRACK)?
    ;

lvalue
    : scalarLvalue
    | DOLLAR LBRACE lvalueList RBRACE
    ;

lvalueList
    : lvalue (COMMA lvalue)*
    ;

assignStmt
    : lvalue ASSIGN expr
    ;

augAssignStmt
    : scalarLvalue AUGOP expr
    ;

incDecStmt
    : scalarLvalue INCOP
    ;

ifStmt
    : IF LPAREN expr RPAREN LBRACE statement* RBRACE
      (ELIF LPAREN expr RPAREN LBRACE statement* RBRACE)*
      (ELSE LBRACE statement* RBRACE)?
    ;

switchStmt
    : SWITCH LPAREN expr RPAREN LBRACE caseClause* defaultClause? RBRACE
    ;

caseClause
    : CASE LPAREN exprList RPAREN LBRACE statement* RBRACE
    ;

defaultClause
    : DEFAULT LBRACE statement* RBRACE
    ;

forStmt
    : FOR LPAREN ID IN LPAREN numLit COMMA numLit RPAREN RPAREN LBRACE statement* RBRACE   # ForRangeStmt
    | FOR LPAREN forInit? SEMI expr? SEMI forStep? RPAREN LBRACE statement* RBRACE        # ForCStyleStmt
    ;

forInit
    : varDecl
    | assignStmt
    ;

forStep
    : incDecStmt
    | augAssignStmt
    | assignStmt
    ;

whileStmt
    : WHILE LPAREN expr RPAREN LBRACE statement* RBRACE
    ;

typeDesc
    : INT
    | BOOL
    | UNSIGNED (LT POS_INT GT)?
    | SIGNED (LT POS_INT GT)?
    ;

expr
    : (PLUS | MINUS | BNOT | LNOT) expr             # UnaryExpr
    | expr (STAR | SLASH | PERCENT) expr            # MulExpr
    | expr (PLUS | MINUS) expr                      # AddExpr
    | expr (SHL | SHR) expr                         # ShiftExpr
    | expr (LE | GE | LT | GT) expr                 # RelExpr
    | expr (EQ | NE) expr                           # EqExpr
    | expr BAND expr                                # BitAndExpr
    | expr BXOR expr                                # BitXorExpr
    | expr BOR expr                                 # BitOrExpr
    | expr LAND expr                                # LogicAndExpr
    | expr LOR expr                                 # LogicOrExpr
    | <assoc=right> expr QUESTION expr COLON expr   # TernaryExpr
    | postfixExpr                                   # PostfixExprRule
    ;

// Strictly non-negative index/slice expressions (rejects unary '-', e.g., a[-1])
indexExpr
    : indexExpr (STAR | SLASH | PERCENT) indexExpr  # IdxMulExpr
    | indexExpr (PLUS | MINUS) indexExpr            # IdxAddExpr
    | indexExpr (SHL | SHR) indexExpr               # IdxShiftExpr
    | LPAREN indexExpr RPAREN                       # IdxParenExpr
    | postfixExpr                                   # IdxPostfixExpr
    ;

// At most 1D array indexing, optionally followed by a bit-slice (a[i][7:0] allowed, a[0][1] rejected)
postfixExpr
    : atom LBRACK indexExpr RBRACK LBRACK indexExpr COLON indexExpr RBRACK   # ArrayElemSliceExpr
    | atom LBRACK indexExpr COLON indexExpr RBRACK                           # SliceExpr
    | atom LBRACK indexExpr RBRACK                                           # ArrayIndexExpr
    | atom                                                                   # AtomExpr
    ;

atom
    : concatExpr                                    # ConcatExprRule
    | builtinCall                                   # BuiltinExpr
    | LPAREN expr RPAREN                            # ParenExpr
    | (TRUE | FALSE)                                # BoolLitExpr
    | ID                                            # IdExpr
    | numLit                                        # NumExpr
    ;

numLit
    : POS_INT
    | NUMBER
    ;

concatExpr
    : DOLLAR LBRACE exprList RBRACE                 # ConcatList
    | (POS_INT | ID) LBRACE expr RBRACE             # ConcatRep
    ;

builtinCall
    : (MIN | MAX) LPAREN expr COMMA expr RPAREN     # MinMaxCall
    | ABS LPAREN expr RPAREN                        # AbsCall
    ;

exprList
    : expr (COMMA expr)*
    ;

// ==========================================
// Lexer Tokens
// ==========================================

// Keywords
IF: 'if';
ELIF: 'elif';
ELSE: 'else';
SWITCH: 'switch';
CASE: 'case';
DEFAULT: 'default';
FOR: 'for';
WHILE: 'while';

IN: 'in';
OUT: 'out';

INT: 'int';
BOOL: 'bool';
UNSIGNED: 'unsigned';
SIGNED: 'signed';

TRUE: 'true';
FALSE: 'false';

MIN: 'min';
MAX: 'max';
ABS: 'abs';

// Directive
AT_MODULE: '@' [mM][oO][dD][uU][lL][eE];

// Multi-char Operators (before single-char)
AUGOP: '+=' | '-=';
INCOP: '++' | '--';

LAND: '&&';
LOR: '||';
SHL: '<<';
SHR: '>>';
EQ: '==';
NE: '!=';
LE: '<=';
GE: '>=';

// Assignment
ASSIGN: '=';

// Single-char Operators
PLUS: '+';
MINUS: '-';
STAR: '*';
SLASH: '/';
PERCENT: '%';
BAND: '&';
BOR: '|';
BXOR: '^';
BNOT: '~';
LNOT: '!';
LT: '<';
GT: '>';
QUESTION: '?';
COLON: ':';
DOLLAR: '$';

// Delimiters
SEMI: ';';
COMMA: ',';
LPAREN: '(';
RPAREN: ')';
LBRACE: '{';
RBRACE: '}';
LBRACK: '[';
RBRACK: ']';

// Literals & Identifiers
POS_INT: [1-9][0-9]*;
NUMBER: [0-9]+;
ID: [a-zA-Z_][a-zA-Z0-9_]*;

// Comments & Whitespace
LINE_COMMENT: ('//' ~[\r\n]* | '#' ~[\r\n]*) -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;
WS: [ \t\r\n]+ -> skip;

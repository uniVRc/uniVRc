# Generated from /mnt/d/UT.CE/CAD/univrc/DSL/univrc-extension/server/grammars/PseudoSynthUniVRc.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,59,403,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        1,0,4,0,56,8,0,11,0,12,0,57,1,0,1,0,1,1,1,1,1,1,1,1,3,1,66,8,1,1,
        1,1,1,1,1,5,1,71,8,1,10,1,12,1,74,9,1,1,1,1,1,1,2,1,2,1,2,5,2,81,
        8,2,10,2,12,2,84,9,2,1,3,1,3,1,3,1,3,1,3,1,4,1,4,1,5,1,5,1,5,3,5,
        96,8,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,
        6,3,6,113,8,6,1,7,1,7,1,7,1,7,1,7,3,7,120,8,7,1,8,1,8,1,8,1,8,1,
        8,3,8,127,8,8,1,8,1,8,3,8,131,8,8,1,9,1,9,1,9,1,9,1,9,1,9,3,9,139,
        8,9,1,10,1,10,1,10,5,10,144,8,10,10,10,12,10,147,9,10,1,11,1,11,
        1,11,1,11,1,12,1,12,1,12,1,12,1,13,1,13,1,13,1,14,3,14,161,8,14,
        1,14,1,14,1,14,1,14,1,14,1,14,5,14,169,8,14,10,14,12,14,172,9,14,
        1,14,1,14,1,14,1,14,1,14,1,14,1,14,5,14,181,8,14,10,14,12,14,184,
        9,14,1,14,1,14,5,14,188,8,14,10,14,12,14,191,9,14,1,14,1,14,1,14,
        5,14,196,8,14,10,14,12,14,199,9,14,1,14,3,14,202,8,14,1,15,3,15,
        205,8,15,1,15,1,15,1,15,1,15,1,15,1,15,5,15,213,8,15,10,15,12,15,
        216,9,15,1,15,3,15,219,8,15,1,15,1,15,1,16,1,16,1,16,1,16,1,16,1,
        16,5,16,229,8,16,10,16,12,16,232,9,16,1,16,1,16,1,17,1,17,1,17,5,
        17,239,8,17,10,17,12,17,242,9,17,1,17,1,17,1,18,1,18,1,18,1,18,1,
        18,1,18,3,18,252,8,18,1,18,1,18,1,18,1,18,3,18,258,8,18,3,18,260,
        8,18,1,19,1,19,1,19,1,19,3,19,266,8,19,1,19,1,19,1,19,1,19,1,19,
        1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,
        1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,
        1,19,1,19,1,19,1,19,1,19,5,19,304,8,19,10,19,12,19,307,9,19,1,20,
        1,20,1,20,1,20,1,20,1,20,3,20,315,8,20,1,20,1,20,1,20,1,20,1,20,
        1,20,1,20,1,20,1,20,5,20,326,8,20,10,20,12,20,329,9,20,1,21,1,21,
        1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,
        1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,3,21,354,8,21,1,22,1,22,
        1,22,1,22,1,22,1,22,1,22,1,22,1,22,3,22,365,8,22,1,23,1,23,1,24,
        1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,379,8,24,1,25,
        1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,3,25,393,
        8,25,1,26,1,26,1,26,5,26,398,8,26,10,26,12,26,401,9,26,1,26,0,2,
        38,40,27,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,
        40,42,44,46,48,50,52,0,11,1,0,7,8,2,0,31,32,39,40,1,0,33,35,1,0,
        31,32,1,0,24,25,2,0,28,29,41,42,1,0,26,27,1,0,13,14,1,0,54,55,2,
        0,54,54,56,56,1,0,15,16,434,0,55,1,0,0,0,2,61,1,0,0,0,4,77,1,0,0,
        0,6,85,1,0,0,0,8,90,1,0,0,0,10,95,1,0,0,0,12,112,1,0,0,0,14,114,
        1,0,0,0,16,121,1,0,0,0,18,138,1,0,0,0,20,140,1,0,0,0,22,148,1,0,
        0,0,24,152,1,0,0,0,26,156,1,0,0,0,28,160,1,0,0,0,30,204,1,0,0,0,
        32,222,1,0,0,0,34,235,1,0,0,0,36,259,1,0,0,0,38,265,1,0,0,0,40,314,
        1,0,0,0,42,353,1,0,0,0,44,364,1,0,0,0,46,366,1,0,0,0,48,378,1,0,
        0,0,50,392,1,0,0,0,52,394,1,0,0,0,54,56,3,2,1,0,55,54,1,0,0,0,56,
        57,1,0,0,0,57,55,1,0,0,0,57,58,1,0,0,0,58,59,1,0,0,0,59,60,5,0,0,
        1,60,1,1,0,0,0,61,62,5,18,0,0,62,63,5,56,0,0,63,65,5,48,0,0,64,66,
        3,4,2,0,65,64,1,0,0,0,65,66,1,0,0,0,66,67,1,0,0,0,67,68,5,49,0,0,
        68,72,5,50,0,0,69,71,3,12,6,0,70,69,1,0,0,0,71,74,1,0,0,0,72,70,
        1,0,0,0,72,73,1,0,0,0,73,75,1,0,0,0,74,72,1,0,0,0,75,76,5,51,0,0,
        76,3,1,0,0,0,77,82,3,6,3,0,78,79,5,47,0,0,79,81,3,6,3,0,80,78,1,
        0,0,0,81,84,1,0,0,0,82,80,1,0,0,0,82,83,1,0,0,0,83,5,1,0,0,0,84,
        82,1,0,0,0,85,86,3,8,4,0,86,87,3,36,18,0,87,88,5,56,0,0,88,89,3,
        10,5,0,89,7,1,0,0,0,90,91,7,0,0,0,91,9,1,0,0,0,92,93,5,52,0,0,93,
        94,5,54,0,0,94,96,5,53,0,0,95,92,1,0,0,0,95,96,1,0,0,0,96,11,1,0,
        0,0,97,98,3,14,7,0,98,99,5,46,0,0,99,113,1,0,0,0,100,101,3,22,11,
        0,101,102,5,46,0,0,102,113,1,0,0,0,103,104,3,24,12,0,104,105,5,46,
        0,0,105,113,1,0,0,0,106,107,3,26,13,0,107,108,5,46,0,0,108,113,1,
        0,0,0,109,113,3,28,14,0,110,113,3,30,15,0,111,113,5,46,0,0,112,97,
        1,0,0,0,112,100,1,0,0,0,112,103,1,0,0,0,112,106,1,0,0,0,112,109,
        1,0,0,0,112,110,1,0,0,0,112,111,1,0,0,0,113,13,1,0,0,0,114,115,3,
        36,18,0,115,116,5,56,0,0,116,119,3,10,5,0,117,118,5,30,0,0,118,120,
        3,38,19,0,119,117,1,0,0,0,119,120,1,0,0,0,120,15,1,0,0,0,121,130,
        5,56,0,0,122,123,5,52,0,0,123,126,3,40,20,0,124,125,5,44,0,0,125,
        127,3,40,20,0,126,124,1,0,0,0,126,127,1,0,0,0,127,128,1,0,0,0,128,
        129,5,53,0,0,129,131,1,0,0,0,130,122,1,0,0,0,130,131,1,0,0,0,131,
        17,1,0,0,0,132,139,3,16,8,0,133,134,5,45,0,0,134,135,5,50,0,0,135,
        136,3,20,10,0,136,137,5,51,0,0,137,139,1,0,0,0,138,132,1,0,0,0,138,
        133,1,0,0,0,139,19,1,0,0,0,140,145,3,18,9,0,141,142,5,47,0,0,142,
        144,3,18,9,0,143,141,1,0,0,0,144,147,1,0,0,0,145,143,1,0,0,0,145,
        146,1,0,0,0,146,21,1,0,0,0,147,145,1,0,0,0,148,149,3,18,9,0,149,
        150,5,30,0,0,150,151,3,38,19,0,151,23,1,0,0,0,152,153,3,16,8,0,153,
        154,5,20,0,0,154,155,3,38,19,0,155,25,1,0,0,0,156,157,3,16,8,0,157,
        158,5,21,0,0,158,27,1,0,0,0,159,161,5,19,0,0,160,159,1,0,0,0,160,
        161,1,0,0,0,161,162,1,0,0,0,162,163,5,1,0,0,163,164,5,48,0,0,164,
        165,3,38,19,0,165,166,5,49,0,0,166,170,5,50,0,0,167,169,3,12,6,0,
        168,167,1,0,0,0,169,172,1,0,0,0,170,168,1,0,0,0,170,171,1,0,0,0,
        171,173,1,0,0,0,172,170,1,0,0,0,173,189,5,51,0,0,174,175,5,2,0,0,
        175,176,5,48,0,0,176,177,3,38,19,0,177,178,5,49,0,0,178,182,5,50,
        0,0,179,181,3,12,6,0,180,179,1,0,0,0,181,184,1,0,0,0,182,180,1,0,
        0,0,182,183,1,0,0,0,183,185,1,0,0,0,184,182,1,0,0,0,185,186,5,51,
        0,0,186,188,1,0,0,0,187,174,1,0,0,0,188,191,1,0,0,0,189,187,1,0,
        0,0,189,190,1,0,0,0,190,201,1,0,0,0,191,189,1,0,0,0,192,193,5,3,
        0,0,193,197,5,50,0,0,194,196,3,12,6,0,195,194,1,0,0,0,196,199,1,
        0,0,0,197,195,1,0,0,0,197,198,1,0,0,0,198,200,1,0,0,0,199,197,1,
        0,0,0,200,202,5,51,0,0,201,192,1,0,0,0,201,202,1,0,0,0,202,29,1,
        0,0,0,203,205,5,19,0,0,204,203,1,0,0,0,204,205,1,0,0,0,205,206,1,
        0,0,0,206,207,5,4,0,0,207,208,5,48,0,0,208,209,3,38,19,0,209,210,
        5,49,0,0,210,214,5,50,0,0,211,213,3,32,16,0,212,211,1,0,0,0,213,
        216,1,0,0,0,214,212,1,0,0,0,214,215,1,0,0,0,215,218,1,0,0,0,216,
        214,1,0,0,0,217,219,3,34,17,0,218,217,1,0,0,0,218,219,1,0,0,0,219,
        220,1,0,0,0,220,221,5,51,0,0,221,31,1,0,0,0,222,223,5,5,0,0,223,
        224,5,48,0,0,224,225,3,52,26,0,225,226,5,49,0,0,226,230,5,50,0,0,
        227,229,3,12,6,0,228,227,1,0,0,0,229,232,1,0,0,0,230,228,1,0,0,0,
        230,231,1,0,0,0,231,233,1,0,0,0,232,230,1,0,0,0,233,234,5,51,0,0,
        234,33,1,0,0,0,235,236,5,6,0,0,236,240,5,50,0,0,237,239,3,12,6,0,
        238,237,1,0,0,0,239,242,1,0,0,0,240,238,1,0,0,0,240,241,1,0,0,0,
        241,243,1,0,0,0,242,240,1,0,0,0,243,244,5,51,0,0,244,35,1,0,0,0,
        245,260,5,9,0,0,246,260,5,10,0,0,247,251,5,11,0,0,248,249,5,41,0,
        0,249,250,5,54,0,0,250,252,5,42,0,0,251,248,1,0,0,0,251,252,1,0,
        0,0,252,260,1,0,0,0,253,257,5,12,0,0,254,255,5,41,0,0,255,256,5,
        54,0,0,256,258,5,42,0,0,257,254,1,0,0,0,257,258,1,0,0,0,258,260,
        1,0,0,0,259,245,1,0,0,0,259,246,1,0,0,0,259,247,1,0,0,0,259,253,
        1,0,0,0,260,37,1,0,0,0,261,262,6,19,-1,0,262,263,7,1,0,0,263,266,
        3,38,19,13,264,266,3,42,21,0,265,261,1,0,0,0,265,264,1,0,0,0,266,
        305,1,0,0,0,267,268,10,12,0,0,268,269,7,2,0,0,269,304,3,38,19,13,
        270,271,10,11,0,0,271,272,7,3,0,0,272,304,3,38,19,12,273,274,10,
        10,0,0,274,275,7,4,0,0,275,304,3,38,19,11,276,277,10,9,0,0,277,278,
        7,5,0,0,278,304,3,38,19,10,279,280,10,8,0,0,280,281,7,6,0,0,281,
        304,3,38,19,9,282,283,10,7,0,0,283,284,5,36,0,0,284,304,3,38,19,
        8,285,286,10,6,0,0,286,287,5,38,0,0,287,304,3,38,19,7,288,289,10,
        5,0,0,289,290,5,37,0,0,290,304,3,38,19,6,291,292,10,4,0,0,292,293,
        5,22,0,0,293,304,3,38,19,5,294,295,10,3,0,0,295,296,5,23,0,0,296,
        304,3,38,19,4,297,298,10,2,0,0,298,299,5,43,0,0,299,300,3,38,19,
        0,300,301,5,44,0,0,301,302,3,38,19,2,302,304,1,0,0,0,303,267,1,0,
        0,0,303,270,1,0,0,0,303,273,1,0,0,0,303,276,1,0,0,0,303,279,1,0,
        0,0,303,282,1,0,0,0,303,285,1,0,0,0,303,288,1,0,0,0,303,291,1,0,
        0,0,303,294,1,0,0,0,303,297,1,0,0,0,304,307,1,0,0,0,305,303,1,0,
        0,0,305,306,1,0,0,0,306,39,1,0,0,0,307,305,1,0,0,0,308,309,6,20,
        -1,0,309,310,5,48,0,0,310,311,3,40,20,0,311,312,5,49,0,0,312,315,
        1,0,0,0,313,315,3,42,21,0,314,308,1,0,0,0,314,313,1,0,0,0,315,327,
        1,0,0,0,316,317,10,5,0,0,317,318,7,2,0,0,318,326,3,40,20,6,319,320,
        10,4,0,0,320,321,7,3,0,0,321,326,3,40,20,5,322,323,10,3,0,0,323,
        324,7,4,0,0,324,326,3,40,20,4,325,316,1,0,0,0,325,319,1,0,0,0,325,
        322,1,0,0,0,326,329,1,0,0,0,327,325,1,0,0,0,327,328,1,0,0,0,328,
        41,1,0,0,0,329,327,1,0,0,0,330,331,3,44,22,0,331,332,5,52,0,0,332,
        333,3,40,20,0,333,334,5,53,0,0,334,335,5,52,0,0,335,336,3,40,20,
        0,336,337,5,44,0,0,337,338,3,40,20,0,338,339,5,53,0,0,339,354,1,
        0,0,0,340,341,3,44,22,0,341,342,5,52,0,0,342,343,3,40,20,0,343,344,
        5,44,0,0,344,345,3,40,20,0,345,346,5,53,0,0,346,354,1,0,0,0,347,
        348,3,44,22,0,348,349,5,52,0,0,349,350,3,40,20,0,350,351,5,53,0,
        0,351,354,1,0,0,0,352,354,3,44,22,0,353,330,1,0,0,0,353,340,1,0,
        0,0,353,347,1,0,0,0,353,352,1,0,0,0,354,43,1,0,0,0,355,365,3,48,
        24,0,356,365,3,50,25,0,357,358,5,48,0,0,358,359,3,38,19,0,359,360,
        5,49,0,0,360,365,1,0,0,0,361,365,7,7,0,0,362,365,5,56,0,0,363,365,
        3,46,23,0,364,355,1,0,0,0,364,356,1,0,0,0,364,357,1,0,0,0,364,361,
        1,0,0,0,364,362,1,0,0,0,364,363,1,0,0,0,365,45,1,0,0,0,366,367,7,
        8,0,0,367,47,1,0,0,0,368,369,5,45,0,0,369,370,5,50,0,0,370,371,3,
        52,26,0,371,372,5,51,0,0,372,379,1,0,0,0,373,374,7,9,0,0,374,375,
        5,50,0,0,375,376,3,38,19,0,376,377,5,51,0,0,377,379,1,0,0,0,378,
        368,1,0,0,0,378,373,1,0,0,0,379,49,1,0,0,0,380,381,7,10,0,0,381,
        382,5,48,0,0,382,383,3,38,19,0,383,384,5,47,0,0,384,385,3,38,19,
        0,385,386,5,49,0,0,386,393,1,0,0,0,387,388,5,17,0,0,388,389,5,48,
        0,0,389,390,3,38,19,0,390,391,5,49,0,0,391,393,1,0,0,0,392,380,1,
        0,0,0,392,387,1,0,0,0,393,51,1,0,0,0,394,399,3,38,19,0,395,396,5,
        47,0,0,396,398,3,38,19,0,397,395,1,0,0,0,398,401,1,0,0,0,399,397,
        1,0,0,0,399,400,1,0,0,0,400,53,1,0,0,0,401,399,1,0,0,0,36,57,65,
        72,82,95,112,119,126,130,138,145,160,170,182,189,197,201,204,214,
        218,230,240,251,257,259,265,303,305,314,325,327,353,364,378,392,
        399
    ]

class PseudoSynthUniVRcParser ( Parser ):

    grammarFileName = "PseudoSynthUniVRc.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'if'", "'elif'", "'else'", "'switch'", 
                     "'case'", "'default'", "'in'", "'out'", "'int'", "'bool'", 
                     "'unsigned'", "'signed'", "'true'", "'false'", "'min'", 
                     "'max'", "'abs'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "'&&'", "'||'", "'<<'", "'>>'", "'=='", 
                     "'!='", "'<='", "'>='", "'='", "'+'", "'-'", "'*'", 
                     "'/'", "'%'", "'&'", "'|'", "'^'", "'~'", "'!'", "'<'", 
                     "'>'", "'?'", "':'", "'$'", "';'", "','", "'('", "')'", 
                     "'{'", "'}'", "'['", "']'" ]

    symbolicNames = [ "<INVALID>", "IF", "ELIF", "ELSE", "SWITCH", "CASE", 
                      "DEFAULT", "IN", "OUT", "INT", "BOOL", "UNSIGNED", 
                      "SIGNED", "TRUE", "FALSE", "MIN", "MAX", "ABS", "AT_MODULE", 
                      "AT_PARALLEL", "AUGOP", "INCOP", "LAND", "LOR", "SHL", 
                      "SHR", "EQ", "NE", "LE", "GE", "ASSIGN", "PLUS", "MINUS", 
                      "STAR", "SLASH", "PERCENT", "BAND", "BOR", "BXOR", 
                      "BNOT", "LNOT", "LT", "GT", "QUESTION", "COLON", "DOLLAR", 
                      "SEMI", "COMMA", "LPAREN", "RPAREN", "LBRACE", "RBRACE", 
                      "LBRACK", "RBRACK", "POS_INT", "NUMBER", "ID", "LINE_COMMENT", 
                      "BLOCK_COMMENT", "WS" ]

    RULE_program = 0
    RULE_moduleDef = 1
    RULE_portList = 2
    RULE_portDecl = 3
    RULE_portDir = 4
    RULE_arrayDim = 5
    RULE_statement = 6
    RULE_varDecl = 7
    RULE_scalarLvalue = 8
    RULE_lvalue = 9
    RULE_lvalueList = 10
    RULE_assignStmt = 11
    RULE_augAssignStmt = 12
    RULE_incDecStmt = 13
    RULE_ifStmt = 14
    RULE_switchStmt = 15
    RULE_caseClause = 16
    RULE_defaultClause = 17
    RULE_typeDesc = 18
    RULE_expr = 19
    RULE_indexExpr = 20
    RULE_postfixExpr = 21
    RULE_atom = 22
    RULE_numLit = 23
    RULE_concatExpr = 24
    RULE_builtinCall = 25
    RULE_exprList = 26

    ruleNames =  [ "program", "moduleDef", "portList", "portDecl", "portDir", 
                   "arrayDim", "statement", "varDecl", "scalarLvalue", "lvalue", 
                   "lvalueList", "assignStmt", "augAssignStmt", "incDecStmt", 
                   "ifStmt", "switchStmt", "caseClause", "defaultClause", 
                   "typeDesc", "expr", "indexExpr", "postfixExpr", "atom", 
                   "numLit", "concatExpr", "builtinCall", "exprList" ]

    EOF = Token.EOF
    IF=1
    ELIF=2
    ELSE=3
    SWITCH=4
    CASE=5
    DEFAULT=6
    IN=7
    OUT=8
    INT=9
    BOOL=10
    UNSIGNED=11
    SIGNED=12
    TRUE=13
    FALSE=14
    MIN=15
    MAX=16
    ABS=17
    AT_MODULE=18
    AT_PARALLEL=19
    AUGOP=20
    INCOP=21
    LAND=22
    LOR=23
    SHL=24
    SHR=25
    EQ=26
    NE=27
    LE=28
    GE=29
    ASSIGN=30
    PLUS=31
    MINUS=32
    STAR=33
    SLASH=34
    PERCENT=35
    BAND=36
    BOR=37
    BXOR=38
    BNOT=39
    LNOT=40
    LT=41
    GT=42
    QUESTION=43
    COLON=44
    DOLLAR=45
    SEMI=46
    COMMA=47
    LPAREN=48
    RPAREN=49
    LBRACE=50
    RBRACE=51
    LBRACK=52
    RBRACK=53
    POS_INT=54
    NUMBER=55
    ID=56
    LINE_COMMENT=57
    BLOCK_COMMENT=58
    WS=59

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(PseudoSynthUniVRcParser.EOF, 0)

        def moduleDef(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ModuleDefContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ModuleDefContext,i)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = PseudoSynthUniVRcParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 54
                self.moduleDef()
                self.state = 57 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==18):
                    break

            self.state = 59
            self.match(PseudoSynthUniVRcParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ModuleDefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def AT_MODULE(self):
            return self.getToken(PseudoSynthUniVRcParser.AT_MODULE, 0)

        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def portList(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.PortListContext,0)


        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.StatementContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.StatementContext,i)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_moduleDef

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitModuleDef" ):
                return visitor.visitModuleDef(self)
            else:
                return visitor.visitChildren(self)




    def moduleDef(self):

        localctx = PseudoSynthUniVRcParser.ModuleDefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_moduleDef)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self.match(PseudoSynthUniVRcParser.AT_MODULE)
            self.state = 62
            self.match(PseudoSynthUniVRcParser.ID)
            self.state = 63
            self.match(PseudoSynthUniVRcParser.LPAREN)
            self.state = 65
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==7 or _la==8:
                self.state = 64
                self.portList()


            self.state = 67
            self.match(PseudoSynthUniVRcParser.RPAREN)
            self.state = 68
            self.match(PseudoSynthUniVRcParser.LBRACE)
            self.state = 72
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                self.state = 69
                self.statement()
                self.state = 74
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 75
            self.match(PseudoSynthUniVRcParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PortListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def portDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.PortDeclContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.PortDeclContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.COMMA)
            else:
                return self.getToken(PseudoSynthUniVRcParser.COMMA, i)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_portList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPortList" ):
                return visitor.visitPortList(self)
            else:
                return visitor.visitChildren(self)




    def portList(self):

        localctx = PseudoSynthUniVRcParser.PortListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_portList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 77
            self.portDecl()
            self.state = 82
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==47:
                self.state = 78
                self.match(PseudoSynthUniVRcParser.COMMA)
                self.state = 79
                self.portDecl()
                self.state = 84
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PortDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def portDir(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.PortDirContext,0)


        def typeDesc(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.TypeDescContext,0)


        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def arrayDim(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ArrayDimContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_portDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPortDecl" ):
                return visitor.visitPortDecl(self)
            else:
                return visitor.visitChildren(self)




    def portDecl(self):

        localctx = PseudoSynthUniVRcParser.PortDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_portDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85
            self.portDir()
            self.state = 86
            self.typeDesc()
            self.state = 87
            self.match(PseudoSynthUniVRcParser.ID)
            self.state = 88
            self.arrayDim()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PortDirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IN(self):
            return self.getToken(PseudoSynthUniVRcParser.IN, 0)

        def OUT(self):
            return self.getToken(PseudoSynthUniVRcParser.OUT, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_portDir

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPortDir" ):
                return visitor.visitPortDir(self)
            else:
                return visitor.visitChildren(self)




    def portDir(self):

        localctx = PseudoSynthUniVRcParser.PortDirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_portDir)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 90
            _la = self._input.LA(1)
            if not(_la==7 or _la==8):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayDimContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACK, 0)

        def POS_INT(self):
            return self.getToken(PseudoSynthUniVRcParser.POS_INT, 0)

        def RBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACK, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_arrayDim

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayDim" ):
                return visitor.visitArrayDim(self)
            else:
                return visitor.visitChildren(self)




    def arrayDim(self):

        localctx = PseudoSynthUniVRcParser.ArrayDimContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_arrayDim)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 95
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==52:
                self.state = 92
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 93
                self.match(PseudoSynthUniVRcParser.POS_INT)
                self.state = 94
                self.match(PseudoSynthUniVRcParser.RBRACK)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varDecl(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.VarDeclContext,0)


        def SEMI(self):
            return self.getToken(PseudoSynthUniVRcParser.SEMI, 0)

        def assignStmt(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AssignStmtContext,0)


        def augAssignStmt(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AugAssignStmtContext,0)


        def incDecStmt(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.IncDecStmtContext,0)


        def ifStmt(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.IfStmtContext,0)


        def switchStmt(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.SwitchStmtContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = PseudoSynthUniVRcParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_statement)
        try:
            self.state = 112
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 97
                self.varDecl()
                self.state = 98
                self.match(PseudoSynthUniVRcParser.SEMI)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 100
                self.assignStmt()
                self.state = 101
                self.match(PseudoSynthUniVRcParser.SEMI)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 103
                self.augAssignStmt()
                self.state = 104
                self.match(PseudoSynthUniVRcParser.SEMI)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 106
                self.incDecStmt()
                self.state = 107
                self.match(PseudoSynthUniVRcParser.SEMI)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 109
                self.ifStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 110
                self.switchStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 111
                self.match(PseudoSynthUniVRcParser.SEMI)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def typeDesc(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.TypeDescContext,0)


        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def arrayDim(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ArrayDimContext,0)


        def ASSIGN(self):
            return self.getToken(PseudoSynthUniVRcParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_varDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarDecl" ):
                return visitor.visitVarDecl(self)
            else:
                return visitor.visitChildren(self)




    def varDecl(self):

        localctx = PseudoSynthUniVRcParser.VarDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_varDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 114
            self.typeDesc()
            self.state = 115
            self.match(PseudoSynthUniVRcParser.ID)
            self.state = 116
            self.arrayDim()
            self.state = 119
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==30:
                self.state = 117
                self.match(PseudoSynthUniVRcParser.ASSIGN)
                self.state = 118
                self.expr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ScalarLvalueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def LBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACK, 0)

        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)


        def RBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACK, 0)

        def COLON(self):
            return self.getToken(PseudoSynthUniVRcParser.COLON, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_scalarLvalue

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitScalarLvalue" ):
                return visitor.visitScalarLvalue(self)
            else:
                return visitor.visitChildren(self)




    def scalarLvalue(self):

        localctx = PseudoSynthUniVRcParser.ScalarLvalueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_scalarLvalue)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            self.match(PseudoSynthUniVRcParser.ID)
            self.state = 130
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==52:
                self.state = 122
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 123
                self.indexExpr(0)
                self.state = 126
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==44:
                    self.state = 124
                    self.match(PseudoSynthUniVRcParser.COLON)
                    self.state = 125
                    self.indexExpr(0)


                self.state = 128
                self.match(PseudoSynthUniVRcParser.RBRACK)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def scalarLvalue(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ScalarLvalueContext,0)


        def DOLLAR(self):
            return self.getToken(PseudoSynthUniVRcParser.DOLLAR, 0)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)

        def lvalueList(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.LvalueListContext,0)


        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_lvalue

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLvalue" ):
                return visitor.visitLvalue(self)
            else:
                return visitor.visitChildren(self)




    def lvalue(self):

        localctx = PseudoSynthUniVRcParser.LvalueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_lvalue)
        try:
            self.state = 138
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [56]:
                self.enterOuterAlt(localctx, 1)
                self.state = 132
                self.scalarLvalue()
                pass
            elif token in [45]:
                self.enterOuterAlt(localctx, 2)
                self.state = 133
                self.match(PseudoSynthUniVRcParser.DOLLAR)
                self.state = 134
                self.match(PseudoSynthUniVRcParser.LBRACE)
                self.state = 135
                self.lvalueList()
                self.state = 136
                self.match(PseudoSynthUniVRcParser.RBRACE)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lvalue(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.LvalueContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.LvalueContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.COMMA)
            else:
                return self.getToken(PseudoSynthUniVRcParser.COMMA, i)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_lvalueList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLvalueList" ):
                return visitor.visitLvalueList(self)
            else:
                return visitor.visitChildren(self)




    def lvalueList(self):

        localctx = PseudoSynthUniVRcParser.LvalueListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 140
            self.lvalue()
            self.state = 145
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==47:
                self.state = 141
                self.match(PseudoSynthUniVRcParser.COMMA)
                self.state = 142
                self.lvalue()
                self.state = 147
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lvalue(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.LvalueContext,0)


        def ASSIGN(self):
            return self.getToken(PseudoSynthUniVRcParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_assignStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignStmt" ):
                return visitor.visitAssignStmt(self)
            else:
                return visitor.visitChildren(self)




    def assignStmt(self):

        localctx = PseudoSynthUniVRcParser.AssignStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_assignStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            self.lvalue()
            self.state = 149
            self.match(PseudoSynthUniVRcParser.ASSIGN)
            self.state = 150
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AugAssignStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def scalarLvalue(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ScalarLvalueContext,0)


        def AUGOP(self):
            return self.getToken(PseudoSynthUniVRcParser.AUGOP, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_augAssignStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAugAssignStmt" ):
                return visitor.visitAugAssignStmt(self)
            else:
                return visitor.visitChildren(self)




    def augAssignStmt(self):

        localctx = PseudoSynthUniVRcParser.AugAssignStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_augAssignStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 152
            self.scalarLvalue()
            self.state = 153
            self.match(PseudoSynthUniVRcParser.AUGOP)
            self.state = 154
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IncDecStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def scalarLvalue(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ScalarLvalueContext,0)


        def INCOP(self):
            return self.getToken(PseudoSynthUniVRcParser.INCOP, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_incDecStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIncDecStmt" ):
                return visitor.visitIncDecStmt(self)
            else:
                return visitor.visitChildren(self)




    def incDecStmt(self):

        localctx = PseudoSynthUniVRcParser.IncDecStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_incDecStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 156
            self.scalarLvalue()
            self.state = 157
            self.match(PseudoSynthUniVRcParser.INCOP)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(PseudoSynthUniVRcParser.IF, 0)

        def LPAREN(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.LPAREN)
            else:
                return self.getToken(PseudoSynthUniVRcParser.LPAREN, i)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)


        def RPAREN(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.RPAREN)
            else:
                return self.getToken(PseudoSynthUniVRcParser.RPAREN, i)

        def LBRACE(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.LBRACE)
            else:
                return self.getToken(PseudoSynthUniVRcParser.LBRACE, i)

        def RBRACE(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.RBRACE)
            else:
                return self.getToken(PseudoSynthUniVRcParser.RBRACE, i)

        def AT_PARALLEL(self):
            return self.getToken(PseudoSynthUniVRcParser.AT_PARALLEL, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.StatementContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.StatementContext,i)


        def ELIF(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.ELIF)
            else:
                return self.getToken(PseudoSynthUniVRcParser.ELIF, i)

        def ELSE(self):
            return self.getToken(PseudoSynthUniVRcParser.ELSE, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_ifStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)




    def ifStmt(self):

        localctx = PseudoSynthUniVRcParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_ifStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 160
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 159
                self.match(PseudoSynthUniVRcParser.AT_PARALLEL)


            self.state = 162
            self.match(PseudoSynthUniVRcParser.IF)
            self.state = 163
            self.match(PseudoSynthUniVRcParser.LPAREN)
            self.state = 164
            self.expr(0)
            self.state = 165
            self.match(PseudoSynthUniVRcParser.RPAREN)
            self.state = 166
            self.match(PseudoSynthUniVRcParser.LBRACE)
            self.state = 170
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                self.state = 167
                self.statement()
                self.state = 172
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 173
            self.match(PseudoSynthUniVRcParser.RBRACE)
            self.state = 189
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 174
                self.match(PseudoSynthUniVRcParser.ELIF)
                self.state = 175
                self.match(PseudoSynthUniVRcParser.LPAREN)
                self.state = 176
                self.expr(0)
                self.state = 177
                self.match(PseudoSynthUniVRcParser.RPAREN)
                self.state = 178
                self.match(PseudoSynthUniVRcParser.LBRACE)
                self.state = 182
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                    self.state = 179
                    self.statement()
                    self.state = 184
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 185
                self.match(PseudoSynthUniVRcParser.RBRACE)
                self.state = 191
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 201
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 192
                self.match(PseudoSynthUniVRcParser.ELSE)
                self.state = 193
                self.match(PseudoSynthUniVRcParser.LBRACE)
                self.state = 197
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                    self.state = 194
                    self.statement()
                    self.state = 199
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 200
                self.match(PseudoSynthUniVRcParser.RBRACE)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SwitchStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SWITCH(self):
            return self.getToken(PseudoSynthUniVRcParser.SWITCH, 0)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)


        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def AT_PARALLEL(self):
            return self.getToken(PseudoSynthUniVRcParser.AT_PARALLEL, 0)

        def caseClause(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.CaseClauseContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.CaseClauseContext,i)


        def defaultClause(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.DefaultClauseContext,0)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_switchStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwitchStmt" ):
                return visitor.visitSwitchStmt(self)
            else:
                return visitor.visitChildren(self)




    def switchStmt(self):

        localctx = PseudoSynthUniVRcParser.SwitchStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_switchStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 204
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 203
                self.match(PseudoSynthUniVRcParser.AT_PARALLEL)


            self.state = 206
            self.match(PseudoSynthUniVRcParser.SWITCH)
            self.state = 207
            self.match(PseudoSynthUniVRcParser.LPAREN)
            self.state = 208
            self.expr(0)
            self.state = 209
            self.match(PseudoSynthUniVRcParser.RPAREN)
            self.state = 210
            self.match(PseudoSynthUniVRcParser.LBRACE)
            self.state = 214
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==5:
                self.state = 211
                self.caseClause()
                self.state = 216
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==6:
                self.state = 217
                self.defaultClause()


            self.state = 220
            self.match(PseudoSynthUniVRcParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CaseClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CASE(self):
            return self.getToken(PseudoSynthUniVRcParser.CASE, 0)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)

        def exprList(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprListContext,0)


        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.StatementContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.StatementContext,i)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_caseClause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCaseClause" ):
                return visitor.visitCaseClause(self)
            else:
                return visitor.visitChildren(self)




    def caseClause(self):

        localctx = PseudoSynthUniVRcParser.CaseClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_caseClause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 222
            self.match(PseudoSynthUniVRcParser.CASE)
            self.state = 223
            self.match(PseudoSynthUniVRcParser.LPAREN)
            self.state = 224
            self.exprList()
            self.state = 225
            self.match(PseudoSynthUniVRcParser.RPAREN)
            self.state = 226
            self.match(PseudoSynthUniVRcParser.LBRACE)
            self.state = 230
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                self.state = 227
                self.statement()
                self.state = 232
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 233
            self.match(PseudoSynthUniVRcParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefaultClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DEFAULT(self):
            return self.getToken(PseudoSynthUniVRcParser.DEFAULT, 0)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.StatementContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.StatementContext,i)


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_defaultClause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefaultClause" ):
                return visitor.visitDefaultClause(self)
            else:
                return visitor.visitChildren(self)




    def defaultClause(self):

        localctx = PseudoSynthUniVRcParser.DefaultClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_defaultClause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 235
            self.match(PseudoSynthUniVRcParser.DEFAULT)
            self.state = 236
            self.match(PseudoSynthUniVRcParser.LBRACE)
            self.state = 240
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 72163147154726418) != 0):
                self.state = 237
                self.statement()
                self.state = 242
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 243
            self.match(PseudoSynthUniVRcParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeDescContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(PseudoSynthUniVRcParser.INT, 0)

        def BOOL(self):
            return self.getToken(PseudoSynthUniVRcParser.BOOL, 0)

        def UNSIGNED(self):
            return self.getToken(PseudoSynthUniVRcParser.UNSIGNED, 0)

        def LT(self):
            return self.getToken(PseudoSynthUniVRcParser.LT, 0)

        def POS_INT(self):
            return self.getToken(PseudoSynthUniVRcParser.POS_INT, 0)

        def GT(self):
            return self.getToken(PseudoSynthUniVRcParser.GT, 0)

        def SIGNED(self):
            return self.getToken(PseudoSynthUniVRcParser.SIGNED, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_typeDesc

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypeDesc" ):
                return visitor.visitTypeDesc(self)
            else:
                return visitor.visitChildren(self)




    def typeDesc(self):

        localctx = PseudoSynthUniVRcParser.TypeDescContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_typeDesc)
        self._la = 0 # Token type
        try:
            self.state = 259
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 245
                self.match(PseudoSynthUniVRcParser.INT)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 246
                self.match(PseudoSynthUniVRcParser.BOOL)
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 3)
                self.state = 247
                self.match(PseudoSynthUniVRcParser.UNSIGNED)
                self.state = 251
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==41:
                    self.state = 248
                    self.match(PseudoSynthUniVRcParser.LT)
                    self.state = 249
                    self.match(PseudoSynthUniVRcParser.POS_INT)
                    self.state = 250
                    self.match(PseudoSynthUniVRcParser.GT)


                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 4)
                self.state = 253
                self.match(PseudoSynthUniVRcParser.SIGNED)
                self.state = 257
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==41:
                    self.state = 254
                    self.match(PseudoSynthUniVRcParser.LT)
                    self.state = 255
                    self.match(PseudoSynthUniVRcParser.POS_INT)
                    self.state = 256
                    self.match(PseudoSynthUniVRcParser.GT)


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class MulExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def STAR(self):
            return self.getToken(PseudoSynthUniVRcParser.STAR, 0)
        def SLASH(self):
            return self.getToken(PseudoSynthUniVRcParser.SLASH, 0)
        def PERCENT(self):
            return self.getToken(PseudoSynthUniVRcParser.PERCENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulExpr" ):
                return visitor.visitMulExpr(self)
            else:
                return visitor.visitChildren(self)


    class RelExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def LE(self):
            return self.getToken(PseudoSynthUniVRcParser.LE, 0)
        def GE(self):
            return self.getToken(PseudoSynthUniVRcParser.GE, 0)
        def LT(self):
            return self.getToken(PseudoSynthUniVRcParser.LT, 0)
        def GT(self):
            return self.getToken(PseudoSynthUniVRcParser.GT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelExpr" ):
                return visitor.visitRelExpr(self)
            else:
                return visitor.visitChildren(self)


    class AddExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def PLUS(self):
            return self.getToken(PseudoSynthUniVRcParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(PseudoSynthUniVRcParser.MINUS, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddExpr" ):
                return visitor.visitAddExpr(self)
            else:
                return visitor.visitChildren(self)


    class BitAndExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def BAND(self):
            return self.getToken(PseudoSynthUniVRcParser.BAND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBitAndExpr" ):
                return visitor.visitBitAndExpr(self)
            else:
                return visitor.visitChildren(self)


    class LogicAndExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def LAND(self):
            return self.getToken(PseudoSynthUniVRcParser.LAND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicAndExpr" ):
                return visitor.visitLogicAndExpr(self)
            else:
                return visitor.visitChildren(self)


    class BitOrExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def BOR(self):
            return self.getToken(PseudoSynthUniVRcParser.BOR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBitOrExpr" ):
                return visitor.visitBitOrExpr(self)
            else:
                return visitor.visitChildren(self)


    class UnaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)

        def PLUS(self):
            return self.getToken(PseudoSynthUniVRcParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(PseudoSynthUniVRcParser.MINUS, 0)
        def BNOT(self):
            return self.getToken(PseudoSynthUniVRcParser.BNOT, 0)
        def LNOT(self):
            return self.getToken(PseudoSynthUniVRcParser.LNOT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpr" ):
                return visitor.visitUnaryExpr(self)
            else:
                return visitor.visitChildren(self)


    class PostfixExprRuleContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def postfixExpr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.PostfixExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPostfixExprRule" ):
                return visitor.visitPostfixExprRule(self)
            else:
                return visitor.visitChildren(self)


    class EqExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def EQ(self):
            return self.getToken(PseudoSynthUniVRcParser.EQ, 0)
        def NE(self):
            return self.getToken(PseudoSynthUniVRcParser.NE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqExpr" ):
                return visitor.visitEqExpr(self)
            else:
                return visitor.visitChildren(self)


    class LogicOrExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def LOR(self):
            return self.getToken(PseudoSynthUniVRcParser.LOR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicOrExpr" ):
                return visitor.visitLogicOrExpr(self)
            else:
                return visitor.visitChildren(self)


    class ShiftExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def SHL(self):
            return self.getToken(PseudoSynthUniVRcParser.SHL, 0)
        def SHR(self):
            return self.getToken(PseudoSynthUniVRcParser.SHR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitShiftExpr" ):
                return visitor.visitShiftExpr(self)
            else:
                return visitor.visitChildren(self)


    class BitXorExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def BXOR(self):
            return self.getToken(PseudoSynthUniVRcParser.BXOR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBitXorExpr" ):
                return visitor.visitBitXorExpr(self)
            else:
                return visitor.visitChildren(self)


    class TernaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def QUESTION(self):
            return self.getToken(PseudoSynthUniVRcParser.QUESTION, 0)
        def COLON(self):
            return self.getToken(PseudoSynthUniVRcParser.COLON, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTernaryExpr" ):
                return visitor.visitTernaryExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PseudoSynthUniVRcParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 38
        self.enterRecursionRule(localctx, 38, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 265
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [31, 32, 39, 40]:
                localctx = PseudoSynthUniVRcParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 262
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1655709892608) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 263
                self.expr(13)
                pass
            elif token in [13, 14, 15, 16, 17, 45, 48, 54, 55, 56]:
                localctx = PseudoSynthUniVRcParser.PostfixExprRuleContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 264
                self.postfixExpr()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 305
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,27,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 303
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,26,self._ctx)
                    if la_ == 1:
                        localctx = PseudoSynthUniVRcParser.MulExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 267
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 268
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 60129542144) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 269
                        self.expr(13)
                        pass

                    elif la_ == 2:
                        localctx = PseudoSynthUniVRcParser.AddExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 270
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 271
                        _la = self._input.LA(1)
                        if not(_la==31 or _la==32):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 272
                        self.expr(12)
                        pass

                    elif la_ == 3:
                        localctx = PseudoSynthUniVRcParser.ShiftExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 273
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 274
                        _la = self._input.LA(1)
                        if not(_la==24 or _la==25):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 275
                        self.expr(11)
                        pass

                    elif la_ == 4:
                        localctx = PseudoSynthUniVRcParser.RelExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 276
                        if not self.precpred(self._ctx, 9):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 9)")
                        self.state = 277
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 6597875073024) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 278
                        self.expr(10)
                        pass

                    elif la_ == 5:
                        localctx = PseudoSynthUniVRcParser.EqExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 279
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 280
                        _la = self._input.LA(1)
                        if not(_la==26 or _la==27):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 281
                        self.expr(9)
                        pass

                    elif la_ == 6:
                        localctx = PseudoSynthUniVRcParser.BitAndExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 282
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 283
                        self.match(PseudoSynthUniVRcParser.BAND)
                        self.state = 284
                        self.expr(8)
                        pass

                    elif la_ == 7:
                        localctx = PseudoSynthUniVRcParser.BitXorExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 285
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 286
                        self.match(PseudoSynthUniVRcParser.BXOR)
                        self.state = 287
                        self.expr(7)
                        pass

                    elif la_ == 8:
                        localctx = PseudoSynthUniVRcParser.BitOrExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 288
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 289
                        self.match(PseudoSynthUniVRcParser.BOR)
                        self.state = 290
                        self.expr(6)
                        pass

                    elif la_ == 9:
                        localctx = PseudoSynthUniVRcParser.LogicAndExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 291
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 292
                        self.match(PseudoSynthUniVRcParser.LAND)
                        self.state = 293
                        self.expr(5)
                        pass

                    elif la_ == 10:
                        localctx = PseudoSynthUniVRcParser.LogicOrExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 294
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 295
                        self.match(PseudoSynthUniVRcParser.LOR)
                        self.state = 296
                        self.expr(4)
                        pass

                    elif la_ == 11:
                        localctx = PseudoSynthUniVRcParser.TernaryExprContext(self, PseudoSynthUniVRcParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 297
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 298
                        self.match(PseudoSynthUniVRcParser.QUESTION)
                        self.state = 299
                        self.expr(0)
                        self.state = 300
                        self.match(PseudoSynthUniVRcParser.COLON)
                        self.state = 301
                        self.expr(2)
                        pass

             
                self.state = 307
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,27,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class IndexExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_indexExpr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class IdxPostfixExprContext(IndexExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.IndexExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def postfixExpr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.PostfixExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdxPostfixExpr" ):
                return visitor.visitIdxPostfixExpr(self)
            else:
                return visitor.visitChildren(self)


    class IdxParenExprContext(IndexExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.IndexExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)
        def indexExpr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,0)

        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdxParenExpr" ):
                return visitor.visitIdxParenExpr(self)
            else:
                return visitor.visitChildren(self)


    class IdxAddExprContext(IndexExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.IndexExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)

        def PLUS(self):
            return self.getToken(PseudoSynthUniVRcParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(PseudoSynthUniVRcParser.MINUS, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdxAddExpr" ):
                return visitor.visitIdxAddExpr(self)
            else:
                return visitor.visitChildren(self)


    class IdxMulExprContext(IndexExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.IndexExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)

        def STAR(self):
            return self.getToken(PseudoSynthUniVRcParser.STAR, 0)
        def SLASH(self):
            return self.getToken(PseudoSynthUniVRcParser.SLASH, 0)
        def PERCENT(self):
            return self.getToken(PseudoSynthUniVRcParser.PERCENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdxMulExpr" ):
                return visitor.visitIdxMulExpr(self)
            else:
                return visitor.visitChildren(self)


    class IdxShiftExprContext(IndexExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.IndexExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)

        def SHL(self):
            return self.getToken(PseudoSynthUniVRcParser.SHL, 0)
        def SHR(self):
            return self.getToken(PseudoSynthUniVRcParser.SHR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdxShiftExpr" ):
                return visitor.visitIdxShiftExpr(self)
            else:
                return visitor.visitChildren(self)



    def indexExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PseudoSynthUniVRcParser.IndexExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 40
        self.enterRecursionRule(localctx, 40, self.RULE_indexExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 314
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,28,self._ctx)
            if la_ == 1:
                localctx = PseudoSynthUniVRcParser.IdxParenExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 309
                self.match(PseudoSynthUniVRcParser.LPAREN)
                self.state = 310
                self.indexExpr(0)
                self.state = 311
                self.match(PseudoSynthUniVRcParser.RPAREN)
                pass

            elif la_ == 2:
                localctx = PseudoSynthUniVRcParser.IdxPostfixExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 313
                self.postfixExpr()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 327
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,30,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 325
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
                    if la_ == 1:
                        localctx = PseudoSynthUniVRcParser.IdxMulExprContext(self, PseudoSynthUniVRcParser.IndexExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_indexExpr)
                        self.state = 316
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 317
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 60129542144) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 318
                        self.indexExpr(6)
                        pass

                    elif la_ == 2:
                        localctx = PseudoSynthUniVRcParser.IdxAddExprContext(self, PseudoSynthUniVRcParser.IndexExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_indexExpr)
                        self.state = 319
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 320
                        _la = self._input.LA(1)
                        if not(_la==31 or _la==32):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 321
                        self.indexExpr(5)
                        pass

                    elif la_ == 3:
                        localctx = PseudoSynthUniVRcParser.IdxShiftExprContext(self, PseudoSynthUniVRcParser.IndexExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_indexExpr)
                        self.state = 322
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 323
                        _la = self._input.LA(1)
                        if not(_la==24 or _la==25):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 324
                        self.indexExpr(4)
                        pass

             
                self.state = 329
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class PostfixExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_postfixExpr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ArrayIndexExprContext(PostfixExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.PostfixExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atom(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AtomContext,0)

        def LBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACK, 0)
        def indexExpr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,0)

        def RBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayIndexExpr" ):
                return visitor.visitArrayIndexExpr(self)
            else:
                return visitor.visitChildren(self)


    class ArrayElemSliceExprContext(PostfixExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.PostfixExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atom(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AtomContext,0)

        def LBRACK(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.LBRACK)
            else:
                return self.getToken(PseudoSynthUniVRcParser.LBRACK, i)
        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)

        def RBRACK(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.RBRACK)
            else:
                return self.getToken(PseudoSynthUniVRcParser.RBRACK, i)
        def COLON(self):
            return self.getToken(PseudoSynthUniVRcParser.COLON, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayElemSliceExpr" ):
                return visitor.visitArrayElemSliceExpr(self)
            else:
                return visitor.visitChildren(self)


    class SliceExprContext(PostfixExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.PostfixExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atom(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AtomContext,0)

        def LBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACK, 0)
        def indexExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.IndexExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.IndexExprContext,i)

        def COLON(self):
            return self.getToken(PseudoSynthUniVRcParser.COLON, 0)
        def RBRACK(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSliceExpr" ):
                return visitor.visitSliceExpr(self)
            else:
                return visitor.visitChildren(self)


    class AtomExprContext(PostfixExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.PostfixExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atom(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.AtomContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtomExpr" ):
                return visitor.visitAtomExpr(self)
            else:
                return visitor.visitChildren(self)



    def postfixExpr(self):

        localctx = PseudoSynthUniVRcParser.PostfixExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_postfixExpr)
        try:
            self.state = 353
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
            if la_ == 1:
                localctx = PseudoSynthUniVRcParser.ArrayElemSliceExprContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 330
                self.atom()
                self.state = 331
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 332
                self.indexExpr(0)
                self.state = 333
                self.match(PseudoSynthUniVRcParser.RBRACK)
                self.state = 334
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 335
                self.indexExpr(0)
                self.state = 336
                self.match(PseudoSynthUniVRcParser.COLON)
                self.state = 337
                self.indexExpr(0)
                self.state = 338
                self.match(PseudoSynthUniVRcParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = PseudoSynthUniVRcParser.SliceExprContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 340
                self.atom()
                self.state = 341
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 342
                self.indexExpr(0)
                self.state = 343
                self.match(PseudoSynthUniVRcParser.COLON)
                self.state = 344
                self.indexExpr(0)
                self.state = 345
                self.match(PseudoSynthUniVRcParser.RBRACK)
                pass

            elif la_ == 3:
                localctx = PseudoSynthUniVRcParser.ArrayIndexExprContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 347
                self.atom()
                self.state = 348
                self.match(PseudoSynthUniVRcParser.LBRACK)
                self.state = 349
                self.indexExpr(0)
                self.state = 350
                self.match(PseudoSynthUniVRcParser.RBRACK)
                pass

            elif la_ == 4:
                localctx = PseudoSynthUniVRcParser.AtomExprContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 352
                self.atom()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtomContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_atom

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class BoolLitExprContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def TRUE(self):
            return self.getToken(PseudoSynthUniVRcParser.TRUE, 0)
        def FALSE(self):
            return self.getToken(PseudoSynthUniVRcParser.FALSE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBoolLitExpr" ):
                return visitor.visitBoolLitExpr(self)
            else:
                return visitor.visitChildren(self)


    class ConcatExprRuleContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def concatExpr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ConcatExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConcatExprRule" ):
                return visitor.visitConcatExprRule(self)
            else:
                return visitor.visitChildren(self)


    class IdExprContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdExpr" ):
                return visitor.visitIdExpr(self)
            else:
                return visitor.visitChildren(self)


    class NumExprContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def numLit(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.NumLitContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumExpr" ):
                return visitor.visitNumExpr(self)
            else:
                return visitor.visitChildren(self)


    class ParenExprContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)
        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenExpr" ):
                return visitor.visitParenExpr(self)
            else:
                return visitor.visitChildren(self)


    class BuiltinExprContext(AtomContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.AtomContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def builtinCall(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.BuiltinCallContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBuiltinExpr" ):
                return visitor.visitBuiltinExpr(self)
            else:
                return visitor.visitChildren(self)



    def atom(self):

        localctx = PseudoSynthUniVRcParser.AtomContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_atom)
        self._la = 0 # Token type
        try:
            self.state = 364
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,32,self._ctx)
            if la_ == 1:
                localctx = PseudoSynthUniVRcParser.ConcatExprRuleContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 355
                self.concatExpr()
                pass

            elif la_ == 2:
                localctx = PseudoSynthUniVRcParser.BuiltinExprContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 356
                self.builtinCall()
                pass

            elif la_ == 3:
                localctx = PseudoSynthUniVRcParser.ParenExprContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 357
                self.match(PseudoSynthUniVRcParser.LPAREN)
                self.state = 358
                self.expr(0)
                self.state = 359
                self.match(PseudoSynthUniVRcParser.RPAREN)
                pass

            elif la_ == 4:
                localctx = PseudoSynthUniVRcParser.BoolLitExprContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 361
                _la = self._input.LA(1)
                if not(_la==13 or _la==14):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 5:
                localctx = PseudoSynthUniVRcParser.IdExprContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 362
                self.match(PseudoSynthUniVRcParser.ID)
                pass

            elif la_ == 6:
                localctx = PseudoSynthUniVRcParser.NumExprContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 363
                self.numLit()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NumLitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def POS_INT(self):
            return self.getToken(PseudoSynthUniVRcParser.POS_INT, 0)

        def NUMBER(self):
            return self.getToken(PseudoSynthUniVRcParser.NUMBER, 0)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_numLit

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumLit" ):
                return visitor.visitNumLit(self)
            else:
                return visitor.visitChildren(self)




    def numLit(self):

        localctx = PseudoSynthUniVRcParser.NumLitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_numLit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 366
            _la = self._input.LA(1)
            if not(_la==54 or _la==55):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConcatExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_concatExpr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ConcatListContext(ConcatExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ConcatExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DOLLAR(self):
            return self.getToken(PseudoSynthUniVRcParser.DOLLAR, 0)
        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)
        def exprList(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprListContext,0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConcatList" ):
                return visitor.visitConcatList(self)
            else:
                return visitor.visitChildren(self)


    class ConcatRepContext(ConcatExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.ConcatExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.LBRACE, 0)
        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)

        def RBRACE(self):
            return self.getToken(PseudoSynthUniVRcParser.RBRACE, 0)
        def POS_INT(self):
            return self.getToken(PseudoSynthUniVRcParser.POS_INT, 0)
        def ID(self):
            return self.getToken(PseudoSynthUniVRcParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConcatRep" ):
                return visitor.visitConcatRep(self)
            else:
                return visitor.visitChildren(self)



    def concatExpr(self):

        localctx = PseudoSynthUniVRcParser.ConcatExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_concatExpr)
        self._la = 0 # Token type
        try:
            self.state = 378
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45]:
                localctx = PseudoSynthUniVRcParser.ConcatListContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 368
                self.match(PseudoSynthUniVRcParser.DOLLAR)
                self.state = 369
                self.match(PseudoSynthUniVRcParser.LBRACE)
                self.state = 370
                self.exprList()
                self.state = 371
                self.match(PseudoSynthUniVRcParser.RBRACE)
                pass
            elif token in [54, 56]:
                localctx = PseudoSynthUniVRcParser.ConcatRepContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 373
                _la = self._input.LA(1)
                if not(_la==54 or _la==56):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 374
                self.match(PseudoSynthUniVRcParser.LBRACE)
                self.state = 375
                self.expr(0)
                self.state = 376
                self.match(PseudoSynthUniVRcParser.RBRACE)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BuiltinCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_builtinCall

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class AbsCallContext(BuiltinCallContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.BuiltinCallContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ABS(self):
            return self.getToken(PseudoSynthUniVRcParser.ABS, 0)
        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)
        def expr(self):
            return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAbsCall" ):
                return visitor.visitAbsCall(self)
            else:
                return visitor.visitChildren(self)


    class MinMaxCallContext(BuiltinCallContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PseudoSynthUniVRcParser.BuiltinCallContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)

        def COMMA(self):
            return self.getToken(PseudoSynthUniVRcParser.COMMA, 0)
        def RPAREN(self):
            return self.getToken(PseudoSynthUniVRcParser.RPAREN, 0)
        def MIN(self):
            return self.getToken(PseudoSynthUniVRcParser.MIN, 0)
        def MAX(self):
            return self.getToken(PseudoSynthUniVRcParser.MAX, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMinMaxCall" ):
                return visitor.visitMinMaxCall(self)
            else:
                return visitor.visitChildren(self)



    def builtinCall(self):

        localctx = PseudoSynthUniVRcParser.BuiltinCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_builtinCall)
        self._la = 0 # Token type
        try:
            self.state = 392
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [15, 16]:
                localctx = PseudoSynthUniVRcParser.MinMaxCallContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 380
                _la = self._input.LA(1)
                if not(_la==15 or _la==16):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 381
                self.match(PseudoSynthUniVRcParser.LPAREN)
                self.state = 382
                self.expr(0)
                self.state = 383
                self.match(PseudoSynthUniVRcParser.COMMA)
                self.state = 384
                self.expr(0)
                self.state = 385
                self.match(PseudoSynthUniVRcParser.RPAREN)
                pass
            elif token in [17]:
                localctx = PseudoSynthUniVRcParser.AbsCallContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 387
                self.match(PseudoSynthUniVRcParser.ABS)
                self.state = 388
                self.match(PseudoSynthUniVRcParser.LPAREN)
                self.state = 389
                self.expr(0)
                self.state = 390
                self.match(PseudoSynthUniVRcParser.RPAREN)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoSynthUniVRcParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoSynthUniVRcParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoSynthUniVRcParser.COMMA)
            else:
                return self.getToken(PseudoSynthUniVRcParser.COMMA, i)

        def getRuleIndex(self):
            return PseudoSynthUniVRcParser.RULE_exprList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprList" ):
                return visitor.visitExprList(self)
            else:
                return visitor.visitChildren(self)




    def exprList(self):

        localctx = PseudoSynthUniVRcParser.ExprListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_exprList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 394
            self.expr(0)
            self.state = 399
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==47:
                self.state = 395
                self.match(PseudoSynthUniVRcParser.COMMA)
                self.state = 396
                self.expr(0)
                self.state = 401
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[19] = self.expr_sempred
        self._predicates[20] = self.indexExpr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 10)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 9)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 8)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 8:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 9:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 10:
                return self.precpred(self._ctx, 2)
         

    def indexExpr_sempred(self, localctx:IndexExprContext, predIndex:int):
            if predIndex == 11:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 12:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 13:
                return self.precpred(self._ctx, 3)
         





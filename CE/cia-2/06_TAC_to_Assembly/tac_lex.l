%{
#include "y.tab.h"
%}
%%
[a-zA-Z][a-zA-Z0-9]*   { yylval.str = strdup(yytext); return ID; }
"="                    return '=';
[+\-*/]                return OP;
\n                     return '\n';
[ \t]                  ;
%%

%{
#include "y.tab.h"
%}
%%
[a-zA-Z]+    { yylval.str = strdup(yytext); return ID; }
[0-9]+       { yylval.str = strdup(yytext); return NUM; }
[+\-*/()]    return yytext[0];
[ \t\n]      ;
.            return yytext[0];
%%

%{
#include "y.tab.h"
%}
%%
"if"        return IF;
"else"      return ELSE;
"=="        return EQ;
[0-9]+      { yylval = atoi(yytext); return NUM; }
[a-zA-Z]+   return ID;
";"|"("|")"|"="  return yytext[0];
[ \t\n]     ;
.           return yytext[0];
%%

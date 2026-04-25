%{
#include <stdio.h>
%}
%token IF ELSE ID NUM EQ
%%
S: IF_CHAIN { printf("\n}\n"); } ;

IF_CHAIN:
    IF '(' ID EQ NUM ')' STMT ELSE_PART
    {
        printf("switch(x){\n"); // Assuming all ifs check 'x'
        printf("case %d: %s break;\n", $5, $7);
    }
;

ELSE_PART:
    ELSE IF_CHAIN
  | ELSE STMT { printf("default: %s\n", $2); }
  | /* empty */
;

STMT:
    ID '=' NUM ';' { $$ = "stmt"; printf("x=%d;", $3); }
;
%%
int main() { yyparse(); return 0; }
int yyerror(char *s) { printf("Error\n"); return 0; }

%{
#include <stdio.h>
FILE *out;
%}
%union { char* str; }
%token <str> ID
%token OP
%%
S: S LINE | LINE ;

LINE: ID '=' ID OP ID '\n' {
        fprintf(out, "LDA %s\n", $3);
        fprintf(out, "LDT %s\n", $5);
        if (*$4 == '+') fprintf(out, "ADDR A,T\n");
        else if (*$4 == '*') fprintf(out, "MULR A,T\n");
        fprintf(out, "STA %s\n\n", $1);
    }
;
%%
int main(){ out = fopen("out.asm","w"); yyparse(); fclose(out); return 0; }

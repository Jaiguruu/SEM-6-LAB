%{
#include <stdio.h>
%}
%union { char* str; }
%token <str> ID NUM
%type <str> E
%%
S: E { fprintf(out, "\n"); } ;

E: E '+' E { fprintf(out,"%s %s + ",$1,$3); $$=""; }
 | E '*' E { fprintf(out,"%s %s * ",$1,$3); $$=""; }
 | '(' E ')' { $$=$2; }
 | ID { fprintf(out,"%s ",$1); $$=$1; }
 | NUM { fprintf(out,"%s ",$1); $$=$1; }
 ;
%%
int main(){ out = fopen("postfix.txt","w"); yyparse(); fclose(out); return 0; }

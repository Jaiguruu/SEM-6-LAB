%{
#include <stdio.h>
#include <stdlib.h>
int temp = 1;
FILE *out;
char* newtemp(){ char *t = malloc(10); sprintf(t,"t%d",temp++); return t; }
%}
%union { char* str; }
%token <str> ID NUM
%type <str> E
%%
S: E { } ;

E: E '+' E { char *t = newtemp(); fprintf(out,"%s = %s + %s\n",t,$1,$3); $$ = t; }
 | E '*' E { char *t = newtemp(); fprintf(out,"%s = %s * %s\n",t,$1,$3); $$ = t; }
 | '(' E ')' { $$=$2; }
 | ID { $$=$1; }
 | NUM { $$=$1; }
 ;
%%
int main(){ out = fopen("threeaddr.txt","w"); yyparse(); fclose(out); return 0; }

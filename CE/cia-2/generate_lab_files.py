import os

base_dir = "d:/Pranav/University/SEM-6/CE/lab/cia-2"

files_to_create = {
    "01_LL1_Parser/parser.py": """# Predefined LL(1) Parsing Table
table = {
    ('E', 'id'): ['T', "E'"],
    ("E'", '+'): ['+', 'T', "E'"],
    ("E'", '$'): [],          # epsilon
    ('T', 'id'): ['id']
}

def parse_ll1(inp):
    stack = ['$', 'E']
    inp = inp.split() + ['$']
    i = 0

    while stack:
        top = stack.pop()
        cur = inp[i]

        if top == cur:
            i += 1
        elif top in ['E', "E'", 'T']:
            if (top, cur) in table:
                prod = table[(top, cur)]
                stack += prod[::-1]   # Push in reverse order
            else:
                return "Invalid"
        else:
            return "Invalid"

    return "Valid" if i == len(inp) else "Invalid"

print(parse_ll1("id + id"))   # Valid
print(parse_ll1("id id"))     # Invalid
""",
    "01_LL1_Parser/README.md": """# LL(1) Parser

## How to Think (Analogy)
Think of the LL(1) parser as a strict bouncer at a club. You (the parser) check the VIP list (Parsing Table). The guest (Current Token) shows up. If they match the next person on the list, you let them in (advance). If the list says "Bring a +1", you expand the rule on your clipboard (push to stack). If they aren't on the list or don't match, you kick them out (Invalid).

## Diagram
```mermaid
flowchart TD
  Start[Stack: $, E <br> Input: tokens + $] --> Pop[Pop Top of Stack]
  Pop --> IsTerminal{Is Top <br> a Terminal?}
  IsTerminal -- Yes --> Match{Matches <br> Input Token?}
  Match -- Yes --> Consume[Consume Token]
  Consume --> Pop
  Match -- No --> Reject[Reject]
  IsTerminal -- No --> Lookup[Lookup Table]
  Lookup --> Found{Rule Found?}
  Found -- Yes --> Push[Push Rule in Reverse]
  Push --> Pop
  Found -- No --> Reject
  Pop -- Stack Empty & Input Empty --> Accept[Accept]
```
""",
    "02_LR1_Parser/parser.py": """# ACTION: (state, terminal) -> ('s', next_state) | ('r', (LHS, length)) | ('acc',)
ACTION = {
    (0, 'id'): ('s', 2),
    (1, '$'): ('acc',),
    (2, '+'): ('r', ('T', 1)),
    (2, '$'): ('r', ('T', 1)),
    (3, '+'): ('s', 4),
    (3, '$'): ('r', ('E', 1)),
    (4, 'id'): ('s', 2),
    (5, '+'): ('r', ('E', 3)),
    (5, '$'): ('r', ('E', 3)),
}

# GOTO: (state, nonterminal) -> next_state
GOTO = { (0, 'E'): 1, (0, 'T'): 3, (4, 'T'): 5 }

def parse_lr1(inp):
    stack = [0]
    inp = inp.split() + ['$']
    i = 0

    while True:
        state = stack[-1]
        token = inp[i]

        if (state, token) not in ACTION: return "Invalid"
        act = ACTION[(state, token)]

        if act[0] == 's':      # Shift
            stack.extend([token, act[1]])
            i += 1
        elif act[0] == 'r':    # Reduce
            A, beta_len = act[1]
            for _ in range(2 * beta_len): stack.pop()
            stack.extend([A, GOTO[(stack[-1], A)]])
        elif act[0] == 'acc':  # Accept
            return "Valid"

print(parse_lr1("id + id"))
""",
    "02_LR1_Parser/README.md": """# LR(1) Parser

## How to Think (Analogy)
Imagine you are assembling a jigsaw puzzle from the bottom up. You take a piece from the box (Shift). Sometimes, you realize you have a complete section (Reduce), so you glue them together into a bigger piece (Non-Terminal) and look at the picture on the box (GOTO table) to know where to go next. When the whole puzzle is one piece and the box is empty, you're done (Accept).

## Diagram
```mermaid
flowchart TD
  Start[Stack: State 0] --> Look[Look at Top State & Input Token]
  Look --> Action[Action Table Lookup]
  Action --> Shift[Shift]
  Action --> Reduce[Reduce]
  Action --> Accept[Accept]
  Action --> Error[Reject]
  
  Shift --> S1[Push Token] --> S2[Push Next State] --> Advance[Advance Input] --> Look
  Reduce --> R1[Pop 2 * Length of RHS] --> R2[Look at new Top State] --> R3[Push LHS] --> R4[GOTO Table Lookup] --> R5[Push New State] --> Look
```
""",
    "03_IfElse_To_Switch/lexer.l": """%{
#include "y.tab.h"
%}
%%
"if"        return IF;
"else"      return ELSE;
"=="        return EQ;
[0-9]+      { yylval = atoi(yytext); return NUM; }
[a-zA-Z]+   return ID;
";"|"("|")"|"="  return yytext[0];
[ \\t\\n]     ;
.           return yytext[0];
%%
""",
    "03_IfElse_To_Switch/parser.y": """%{
#include <stdio.h>
%}
%token IF ELSE ID NUM EQ
%%
S: IF_CHAIN { printf("\\n}\\n"); } ;

IF_CHAIN:
    IF '(' ID EQ NUM ')' STMT ELSE_PART
    {
        printf("switch(x){\\n"); // Assuming all ifs check 'x'
        printf("case %d: %s break;\\n", $5, $7);
    }
;

ELSE_PART:
    ELSE IF_CHAIN
  | ELSE STMT { printf("default: %s\\n", $2); }
  | /* empty */
;

STMT:
    ID '=' NUM ';' { $$ = "stmt"; printf("x=%d;", $3); }
;
%%
int main() { yyparse(); return 0; }
int yyerror(char *s) { printf("Error\\n"); return 0; }
""",
    "03_IfElse_To_Switch/README.md": """# If-Else to Switch-Case

## How to Think (Analogy)
Imagine you are a translator at a UN meeting listening to someone stuttering. The speaker says "If X is 1, do A. Or else if X is 2, do B." Instead of waiting until the end, the moment you hear the condition, you immediately write down "case 1: do A" and ignore the messy "else ifs". You streamline the stuttering speech into a clean list of cases on the fly.

## Diagram
```mermaid
sequenceDiagram
  participant Lexer
  participant Parser
  participant Output
  
  Lexer->>Parser: Sends IF '(' ID EQ NUM ')' STMT
  Parser->>Output: Prints "switch(x) {"
  Parser->>Output: Prints "case [NUM]: [STMT] break;"
  Lexer->>Parser: Sends ELSE IF '(' ID EQ ...
  Parser->>Output: Prints "case [NUM2]: [STMT2] break;"
  Lexer->>Parser: Sends ELSE STMT
  Parser->>Output: Prints "default: [STMT]"
```
""",
    "04_TAC_Postfix/common.l": """%{
#include "y.tab.h"
%}
%%
[a-zA-Z]+    { yylval.str = strdup(yytext); return ID; }
[0-9]+       { yylval.str = strdup(yytext); return NUM; }
[+\\-*/()]    return yytext[0];
[ \\t\\n]      ;
.            return yytext[0];
%%
""",
    "04_TAC_Postfix/tac.y": """%{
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

E: E '+' E { char *t = newtemp(); fprintf(out,"%s = %s + %s\\n",t,$1,$3); $$ = t; }
 | E '*' E { char *t = newtemp(); fprintf(out,"%s = %s * %s\\n",t,$1,$3); $$ = t; }
 | '(' E ')' { $$=$2; }
 | ID { $$=$1; }
 | NUM { $$=$1; }
 ;
%%
int main(){ out = fopen("threeaddr.txt","w"); yyparse(); fclose(out); return 0; }
""",
    "04_TAC_Postfix/postfix.y": """%{
#include <stdio.h>
%}
%union { char* str; }
%token <str> ID NUM
%type <str> E
%%
S: E { fprintf(out, "\\n"); } ;

E: E '+' E { fprintf(out,"%s %s + ",$1,$3); $$=""; }
 | E '*' E { fprintf(out,"%s %s * ",$1,$3); $$=""; }
 | '(' E ')' { $$=$2; }
 | ID { fprintf(out,"%s ",$1); $$=$1; }
 | NUM { fprintf(out,"%s ",$1); $$=$1; }
 ;
%%
int main(){ out = fopen("postfix.txt","w"); yyparse(); fclose(out); return 0; }
""",
    "04_TAC_Postfix/README.md": """# Three-Address Code & Postfix

## How to Think (Analogy)
Imagine a chef preparing a complex recipe (the expression `a + b * c`). 
- **Postfix:** The chef just lists the ingredients in the exact order they need to be tossed into the pan (operands first, then operator). So, `a b c * +`.
- **TAC:** The chef writes down separate mini-recipes on sticky notes. "Step 1: mix egg and flour (`t1 = b * c`). Step 2: add milk to step 1 (`t2 = a + t1`)."

## Diagram
```mermaid
flowchart LR
  Expr[a + b * c] --> Lexer[Lexer]
  Lexer --> Parser[YACC Parser]
  Parser -- Postfix Rule --> POut[a b c * +]
  Parser -- TAC Rule --> TOut[t1 = b * c <br> t2 = a + t1]
```
""",
    "05_CSE_Elimination/cse.py": """def cse(code):
    expr_map, val_map, out = {}, {}, []

    for line in code:
        lhs, rhs = [x.strip() for x in line.split('=')]
        # Replace RHS variables with their mapped versions
        rhs = ' '.join(val_map.get(t, t) for t in rhs.split())

        if rhs in expr_map:
            val_map[lhs] = expr_map[rhs]   # Reuse existing computation
        else:
            expr_map[rhs] = lhs
            val_map[lhs] = lhs
            out.append(f"{lhs} = {rhs}")

    return out

code = ["t1 = a + b", "t2 = a + b", "t3 = t1 + c", "t4 = a + b"]
print("\\n".join(cse(code))) 
# Output:
# t1 = a + b
# t3 = t1 + c
""",
    "05_CSE_Elimination/README.md": """# Common Sub-Expression Elimination

## How to Think (Analogy)
Think of an incredibly lazy mathematician. If they calculate `234 * 45` once and write it on a sticky note labeled `t1` (`t1 = 10530`), the next time they see `234 * 45` on their worksheet, they refuse to do the math. They simply point to the sticky note `t1` instead of calculating it again.

## Diagram
```mermaid
flowchart TD
  Line[Read Line: LHS = RHS] --> Normalize[Normalize RHS variables]
  Normalize --> Check{Is RHS in memory?}
  Check -- Yes --> Map[Map LHS to Old Temp]
  Check -- No --> Store[Store RHS in memory]
  Store --> Print[Print LHS = RHS]
```
""",
    "06_TAC_to_Assembly/tac_lex.l": """%{
#include "y.tab.h"
%}
%%
[a-zA-Z][a-zA-Z0-9]*   { yylval.str = strdup(yytext); return ID; }
"="                    return '=';
[+\\-*/]                return OP;
\\n                     return '\\n';
[ \\t]                  ;
%%
""",
    "06_TAC_to_Assembly/asm_gen.y": """%{
#include <stdio.h>
FILE *out;
%}
%union { char* str; }
%token <str> ID
%token OP
%%
S: S LINE | LINE ;

LINE: ID '=' ID OP ID '\\n' {
        fprintf(out, "LDA %s\\n", $3);
        fprintf(out, "LDT %s\\n", $5);
        if (*$4 == '+') fprintf(out, "ADDR A,T\\n");
        else if (*$4 == '*') fprintf(out, "MULR A,T\\n");
        fprintf(out, "STA %s\\n\\n", $1);
    }
;
%%
int main(){ out = fopen("out.asm","w"); yyparse(); fclose(out); return 0; }
""",
    "06_TAC_to_Assembly/README.md": """# TAC to Assembly Backend

## How to Think (Analogy)
Think of a literal-minded translator converting eloquent English into caveman speak. 
- English: `t1 = a + b`. 
- Caveman translator reads it and writes: `Find A. Find B. Smash together. Put in T1.` 
The YACC parser sees the pattern, and immediately prints the hardcoded "caveman" assembly lines.

## Diagram
```mermaid
flowchart TD
  TAC[TAC Line: t1 = a + b] --> Parse[YACC matches Pattern]
  Parse --> EmitLDA[Emit: LDA a]
  EmitLDA --> EmitLDT[Emit: LDT b]
  EmitLDT --> Op{Operator?}
  Op -- + --> Add[Emit: ADDR A,T]
  Op -- * --> Mul[Emit: MULR A,T]
  Add --> EmitSTA[Emit: STA t1]
  Mul --> EmitSTA
```
""",
    "07_Local_List_Scheduling/schedule.py": """def schedule(graph, delay):
    # Calculate indegrees
    indeg = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            indeg[v] += 1

    ready = [u for u in graph if indeg[u] == 0]
    active = []
    S = {}
    cycle = 1

    while ready or active:
        if ready:
            op = ready.pop(0)
            S[op] = cycle        # Record start cycle
            active.append(op)

        cycle += 1

        for op in active[:]:
            if S[op] + delay[op] <= cycle:
                active.remove(op)
                # Release children
                for s in graph[op]:
                    indeg[s] -= 1
                    if indeg[s] == 0:
                        ready.append(s)

    return S

graph = { 'A': ['C'], 'B': ['C'], 'C': ['D'], 'D': [] }
delay = { 'A': 1, 'B': 1, 'C': 2, 'D': 1 }
print(schedule(graph, delay)) # {'A': 1, 'B': 2, 'C': 3, 'D': 5}
""",
    "07_Local_List_Scheduling/README.md": """# Local List Scheduling

## How to Think (Analogy)
Imagine you are an airport air traffic controller. Planes (Operations) can't take off until their prep work (Dependencies) is done. You keep a "Ready for Takeoff" list. Every minute (Cycle), you launch a plane and move it to the "In Air" (Active) list. Once it lands (its Delay time passes), you tell the next connected planes they can start prepping.

## Diagram
```mermaid
flowchart TD
  Start[Calculate Dependencies] --> Ready[Add 0-dependency nodes to Ready List]
  Ready --> Loop{Ready or Active <br> Not Empty?}
  Loop -- Yes --> CheckReady{Is Ready List empty?}
  CheckReady -- No --> Pop[Pop Node] --> Sched[Schedule Node] --> AddActive[Add to Active List]
  CheckReady -- Yes --> Inc[Increment Cycle]
  AddActive --> Inc
  Inc --> CheckActive[Check Active Nodes]
  CheckActive --> Done{Node finished?}
  Done -- Yes --> Remove[Remove from Active] --> Unlock[Unlock Children]
  Unlock --> NewReady{Child deps == 0?}
  NewReady -- Yes --> AddReady[Add to Ready]
  Done -- No --> Loop
  NewReady -- No --> Loop
  Loop -- No --> Finish[Return Schedule]
```
"""
}

for filepath, content in files_to_create.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Created all directories and files.")

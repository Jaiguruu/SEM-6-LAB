# Three-Address Code & Postfix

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

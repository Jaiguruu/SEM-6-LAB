# If-Else to Switch-Case

## How to Think (Analogy)
Imagine you are a translator at a UN meeting listening to someone stuttering. The speaker says "If X is 1, do A. Or else if X is 2, do B." Instead of waiting until the end, the moment you hear the condition, you immediately write down "case 1: do A" and ignore the messy "else ifs". You streamline the stuttering speech into a clean list of cases on the fly.

## Diagram
```mermaid
sequenceDiagram
  participant Lexer
  participant Parser
  participant Output
  
  Lexer->>Parser: Sends IF ( ID EQ NUM ) STMT
  Parser->>Output: Prints switch(x)
  Parser->>Output: Prints case NUM: STMT break;
  Lexer->>Parser: Sends ELSE IF ( ID EQ NUM2 ) STMT2
  Parser->>Output: Prints case NUM2: STMT2 break;
  Lexer->>Parser: Sends ELSE STMT
  Parser->>Output: Prints default: STMT
```

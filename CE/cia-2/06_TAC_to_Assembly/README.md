# TAC to Assembly Backend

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

# LR(1) Parser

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

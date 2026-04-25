# Common Sub-Expression Elimination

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

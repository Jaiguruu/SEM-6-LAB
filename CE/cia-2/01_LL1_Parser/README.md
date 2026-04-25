# LL(1) Parser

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

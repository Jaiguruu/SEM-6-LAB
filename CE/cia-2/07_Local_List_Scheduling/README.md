# Local List Scheduling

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

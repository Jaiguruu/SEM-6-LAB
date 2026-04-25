def schedule(graph, delay):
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

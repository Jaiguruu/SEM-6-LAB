def cse(code):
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
print("\n".join(cse(code))) 
# Output:
# t1 = a + b
# t3 = t1 + c

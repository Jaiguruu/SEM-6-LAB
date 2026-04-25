# ACTION: (state, terminal) -> ('s', next_state) | ('r', (LHS, length)) | ('acc',)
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

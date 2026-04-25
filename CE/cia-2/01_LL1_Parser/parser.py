# Predefined LL(1) Parsing Table
table = {
    ('E', 'id'): ['T', "E'"],
    ("E'", '+'): ['+', 'T', "E'"],
    ("E'", '$'): [],          # epsilon
    ('T', 'id'): ['id']
}

def parse_ll1(inp):
    stack = ['$', 'E']
    inp = inp.split() + ['$']
    i = 0

    while stack:
        top = stack.pop()
        cur = inp[i]

        if top == cur:
            i += 1
        elif top in ['E', "E'", 'T']:
            if (top, cur) in table:
                prod = table[(top, cur)]
                stack += prod[::-1]   # Push in reverse order
            else:
                return "Invalid"
        else:
            return "Invalid"

    return "Valid" if i == len(inp) else "Invalid"

print(parse_ll1("id + id"))   # Valid
print(parse_ll1("id id"))     # Invalid

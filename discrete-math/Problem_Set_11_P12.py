from itertools import permutations, product
from math import factorial

def associative(t, n):
    return all(t[t[a][b]][c] == t[a][t[b][c]]
               for a,b,c in product(range(n), repeat=3))

def is_group(t, n):
    for e in range(n):
        if all(t[e][a] == t[a][e] == a for a in range(n)):
            return all(any(t[a][b] == t[b][a] == e
                           for b in range(n)) for a in range(n))
    return False

for n in (2, 3):
    rows = list(permutations(range(n)))
    total = assoc = groups = repaired = 0
    example = None
    for t in product(rows, repeat=n):
        total += 1
        if not associative(t, n):
            continue
        assoc += 1
        g = is_group(t, n)
        groups += g
        col = any(len({t[a][c] for a in range(n)}) == n
                  for c in range(n))
        repaired += col
        assert col == g
        if not g and example is None:
            example = t
    assert total == factorial(n)**n
    print(f"n={n}: total={total}, associative={assoc}, "
          f"groups={groups}, repaired={repaired}")
    print("non-group example:", example)

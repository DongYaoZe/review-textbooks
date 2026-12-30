from functools import lru_cache
from itertools import product

@lru_cache(None)
def parses(w: str) -> int:
    if w == "":
        return 1
    total = 0
    first = w[0]
    close = "1" if first == "0" else "0"
    # root is first + u + close + v
    for j in range(1, len(w)):
        if w[j] != close:
            continue
        u, v = w[1:j], w[j+1:]
        total += parses(u) * parses(v)
    return total

def balanced(w):
    return w.count("0") == w.count("1")

all_rows = []
for n in range(0, 9):
    for bits in product("01", repeat=n):
        w = "".join(bits)
        c = parses(w)
        if c:
            all_rows.append((n, w, c, balanced(w)))

print("generated_count_by_length:")
for n in range(0, 9):
    rows=[r for r in all_rows if r[0]==n]
    print(n, len(rows), "generated;", "max parses", max([r[2] for r in rows], default=0))

amb = [r for r in all_rows if r[2] > 1]
print("shortest_ambiguous =", min(amb, key=lambda r:r[0]) if amb else None)
print("length4_balanced_counts:")
for w in map("".join, product("01", repeat=4)):
    if balanced(w):
        print(w, parses(w))

print("manual_checks:")
for w in ["", "01", "10", "0011", "0101", "0110", "1001", "1010", "1100"]:
    print(repr(w), parses(w))

A=[]
for n in range(7):
    w="01"*n
    A.append(parses(w))
print("A_0_to_A_6 =", A)
print("A6 =", A[6])

# finite experiment: generated iff balanced for lengths <=8
ok=True
for n in range(9):
    for bits in product("01", repeat=n):
        w="".join(bits)
        if (parses(w)>0) != balanced(w):
            ok=False
            print("mismatch", w, parses(w), balanced(w))
print("generated_iff_balanced_upto8 =", ok)

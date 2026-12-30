from itertools import product

states = list(product((0, 1), repeat=11))

def out(x):
    b = x[:10]
    d = x[10]
    return int(bool(b[0] or (b[1] ^ d)))

def T(x):
    b = x[:10]
    d = x[10]
    return (
        b[1] ^ d,
        b[2] ^ d,
        b[3], b[4], b[5], b[6], b[7], b[8], b[9],
        b[0],
        d,
    )

def S(x):
    b = list(x[:10])
    d = x[10]
    b[1] ^= 1
    return tuple(b + [d ^ 1])

def canonical_refine(label):
    sig_to_id = {}
    new = {}
    for x in states:
        sig = (label[x], label[T(x)], label[S(x)])
        if sig not in sig_to_id:
            sig_to_id[sig] = len(sig_to_id)
        new[x] = sig_to_id[sig]
    return new

def same_partition(a, b):
    # A refinement is stable iff every old class maps to exactly one new class
    # and no two old classes merge.
    old_to_new = {}
    new_to_old = {}
    for x in states:
        oa, nb = a[x], b[x]
        if oa in old_to_new and old_to_new[oa] != nb:
            return False
        if nb in new_to_old and new_to_old[nb] != oa:
            return False
        old_to_new[oa] = nb
        new_to_old[nb] = oa
    return True

label = {x: out(x) for x in states}
counts = [len(set(label.values()))]

while True:
    new = canonical_refine(label)
    counts.append(len(set(new.values())))
    if same_partition(label, new):
        label = new
        break
    label = new

print("state_count =", len(states))
print("group_counts =", counts)
print("minimum_labels =", len(set(label.values())))
print("S_pair_always_same =", all(label[x] == label[S(x)] for x in states))

zero = (0,) * 11
only_b10 = (0,0,0,0,0,0,0,0,0,1,0)
print("zero_group =", label[zero])
print("only_b10_group =", label[only_b10])
print("zero_and_only_b10_same =", label[zero] == label[only_b10])

"""Problem Set 16, 第 15 题。Python 3.10+，只用标准库。"""
from collections import Counter
from itertools import combinations
from math import prod


def enumerate_graphs(n):
    pairs = list(combinations(range(n), 2))
    neighbors = [0] * n
    counts = Counter()
    total = 1 << len(pairs)
    # 按格雷码顺序遍历所有边集。第 t 步翻转 t 的最低位 1 对应的边。
    for t in range(total):
        if t:
            u, v = pairs[(t & -t).bit_length() - 1]
            neighbors[u] ^= 1 << v
            neighbors[v] ^= 1 << u
        for u, v in pairs:
            if (neighbors[u] & neighbors[v]).bit_count() != 1:
                break
        else:
            degrees = tuple(sorted((x.bit_count() for x in neighbors), reverse=True))
            counts[degrees] += 1
            # 已通过共同邻点检验，另查是否有中心，以及删中心后是否恰好成对。
            center = next(i for i, x in enumerate(neighbors) if x.bit_count() == n - 1)
            assert all((x & ~(1 << center)).bit_count() == 1
                       for i, x in enumerate(neighbors) if i != center)
    return total, counts


if __name__ == "__main__":
    for n in range(3, 8):
        total, counts = enumerate_graphs(n)
        # 独立计数交叉检查。K3 的三个顶点都能当中心，只计一次。
        predicted = 0 if n % 2 == 0 else (1 if n == 3 else n * prod(range(n - 2, 0, -2)))
        assert sum(counts.values()) == predicted
        print(n, total, sum(counts.values()), dict(counts))

"""第 9 题数值核验。仅使用 Python 标准库，不枚举生成树。"""
from itertools import combinations

V = set("ABCDEF")
cost = dict(AB=1, BC=2, CD=3, CE=4, EF=5, AC=6, BD=7, BE=8, DF=9, AF=10)


def prim(edges):
    """从 A 出发求最小生成树。图不连通时返回 None。"""
    seen, tree = {"A"}, []
    while seen != V:
        crossing = [e for e in edges if len(set(e) & seen) == 1]
        if not crossing:
            return None
        e = min(crossing, key=cost.get)
        seen.update(e)
        tree.append(e)
    return tree


def weight(edges):
    return sum(cost[e] for e in edges)


def check():
    tree = set(prim(cost))
    extras = set(cost) - tree
    print("原树", sorted(tree), weight(tree))
    for e in sorted(tree):
        keep = tree - {e}
        candidates = [f for f in extras if prim(keep | {f}) is not None]
        f = min(candidates, key=cost.get)
        # 重新求解时不保留任何原树边，允许更换多条线路。
        rebuilt = prim(set(cost) - {e})
        assert weight(keep | {f}) == weight(rebuilt)
        print("故障", e, "候选", sorted(candidates), "选取", f,
              "总成本", weight(rebuilt), "Prim 顺序", rebuilt)
    feasible = []
    for k in range(3):
        for backup in combinations(sorted(extras), k):
            if all(prim((tree - {e}) | set(backup)) is not None for e in tree):
                feasible.append((weight(backup), backup))
    print("全部可行备用组合（按成本升序）", sorted(feasible))


if __name__ == "__main__":
    check()

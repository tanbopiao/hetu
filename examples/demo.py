"""河图演示：生成对 → 建图 → 拓扑序 → 断链/成环现形。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hetu import HetuError, HetuGraph, direction_of, generation_pairs


def main() -> None:
    print("== 河图生成对 ==")
    for sheng, cheng in generation_pairs():
        d1, d2 = direction_of(sheng), direction_of(cheng)
        print(f"  生数 {sheng}（{d1[0]}·{d1[1]}）→ 成数 {cheng}（{d2[0]}·{d2[1]}）")

    print("\n== 以生成对立节点建图 ==")
    g = HetuGraph()
    for sheng, cheng in generation_pairs():
        g.add_node(f"生{sheng}")
        g.add_node(f"成{cheng}")
    for sheng, cheng in generation_pairs():
        g.add_edge(f"生{sheng}", f"成{cheng}")
    ok, detail = g.verify()
    print(f"  校验：{detail}")

    print("\n== 生成序（拓扑序）==")
    print("  " + " -> ".join(g.topological_order()))

    print("\n== 断链现形 ==")
    try:
        g.add_edge("生1", "幽灵节点")
    except HetuError as e:
        print(f"  拒绝：{e}")

    print("\n== 成环拒绝 ==")
    try:
        g.add_edge("成6", "生1")
    except HetuError as e:
        print(f"  拒绝：{e}")


if __name__ == "__main__":
    main()

"""河图 CLI：self 自检 / demo 演示。纯标准库，零依赖。

用法：
    python hetu_cli.py self
    python hetu_cli.py demo
"""

import argparse
import sys

from hetu import HetuError, HetuGraph, direction_of, generation_pairs


def _self() -> int:
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))

    # 1) 生成对表值
    check("生成对 一六/二七/三八/四九/五十",
          generation_pairs() == [(1, 6), (2, 7), (3, 8), (4, 9), (5, 10)])
    # 2) 方位表抽查
    check("方位表 天一北方水/地十中央土",
          direction_of(1) == ("北", "水") and direction_of(10) == ("中", "土"))
    # 3) 重名拒绝（只增不覆盖）
    g = HetuGraph()
    g.add_node("天一")
    try:
        g.add_node("天一")
        dup = False
    except HetuError:
        dup = True
    check("重名拒绝（只增不覆盖）", dup)
    # 4) 断链现形
    try:
        g.add_edge("天一", "未立")
        dangling = False
    except HetuError:
        dangling = True
    check("断链现形（引用未立节点拒绝）", dangling)
    # 5) 成环拒绝并回滚
    g.add_node("地六")
    g.add_node("天五")
    g.add_edge("天一", "地六")
    g.add_edge("地六", "天五")
    try:
        g.add_edge("天五", "天一")
        cycle = False
    except HetuError:
        cycle = True
    check("成环拒绝", cycle and g.edges() == [("天一", "地六"), ("地六", "天五")])
    # 6) 拓扑序与校验
    order = g.topological_order()
    ok, detail = g.verify()
    check("生成有序（拓扑序）", order.index("天一") < order.index("地六") < order.index("天五"))
    check("图谱自洽校验", ok and "3 节点" in detail)

    width = max(len(n) for n, _ in checks)
    all_pass = True
    for name, passed in checks:
        all_pass = all_pass and passed
        print(f"  [{'PASS' if passed else 'FAIL'}] {name.ljust(width)}")
    print("自检: 全绿" if all_pass else "自检: 存在失败")
    return 0 if all_pass else 1


def _demo() -> int:
    print("== 河图生成对 ==")
    for sheng, cheng in generation_pairs():
        d1 = direction_of(sheng)
        d2 = direction_of(cheng)
        print(f"  生数 {sheng}（{d1[0]}·{d1[1]}）→ 成数 {cheng}（{d2[0]}·{d2[1]}）")

    print("\n== 以生成对立节点建图 ==")
    g = HetuGraph()
    for sheng, cheng in generation_pairs():
        g.add_node(f"生{sheng}")
        g.add_node(f"成{cheng}")
    for sheng, cheng in generation_pairs():
        g.add_edge(f"生{sheng}", f"成{cheng}")
    g.add_edge("生1", "生2")  # 生数之间亦有相生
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
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="河图 · 数之原（图谱语义算子）")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("self", help="自检断言")
    sub.add_parser("demo", help="演示：生成对→建图→拓扑序→断链/成环现形")
    args = parser.parse_args()
    if args.cmd == "self":
        return _self()
    return _demo()


if __name__ == "__main__":
    sys.exit(main())

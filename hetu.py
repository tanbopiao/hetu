"""河图 · 数之原（hetu）

道统出处：河出图，天一生水，地六成之——生成有序，数不虚设。
工程映射：图谱（有向无环图）——
  1) 节点生成与关联：节点先立、边后连，重复节点拒绝（只增不覆盖）；
  2) 生成有序：图必须无环（成环即拒绝），拓扑序即生成序；
  3) 断链现形：边所引节点必须存在，悬空引用在校验时现形；
  4) 生成对：河图生数成数之配（一六、二七、三八、四九、五十），
     作图谱最小可验证样本。

纯标准库，零依赖。
"""

from __future__ import annotations

__version__ = "0.1.0"


class HetuError(ValueError):
    """河图算子入参或不变量违规。"""


# --------------------------------------------------------------- 生成对

# 河图方位表：数 -> (方位, 行)
DIRECTION_TABLE = {
    1: ("北", "水"), 6: ("北", "水"),
    2: ("南", "火"), 7: ("南", "火"),
    3: ("东", "木"), 8: ("东", "木"),
    4: ("西", "金"), 9: ("西", "金"),
    5: ("中", "土"), 10: ("中", "土"),
}

GENERATION_PAIRS = ((1, 6), (2, 7), (3, 8), (4, 9), (5, 10))


def generation_pairs() -> list[tuple[int, int]]:
    """河图生成对：生数一至五，成数六至十，一一生之。"""
    return [tuple(p) for p in GENERATION_PAIRS]


def direction_of(n: int) -> tuple[str, str]:
    """查河图方位表；数不在一至十即拒绝。"""
    if n not in DIRECTION_TABLE:
        raise HetuError(f"数 {n} 不在河图一至十之列")
    return DIRECTION_TABLE[n]


# --------------------------------------------------------------- 图谱

class HetuGraph:
    """有向无环图谱：节点生成与关联，断链现形，成环拒绝。"""

    def __init__(self) -> None:
        self._nodes: dict[str, object] = {}
        self._edges: list[tuple[str, str]] = []

    # ---- 立（节点生成）
    def add_node(self, node_id: str, value: object = None) -> None:
        if not node_id:
            raise HetuError("节点标识不可为空")
        if node_id in self._nodes:
            raise HetuError(f"节点 {node_id} 已立，重名拒绝（只增不覆盖）")
        self._nodes[node_id] = value

    # ---- 连（关联）
    def add_edge(self, src: str, dst: str) -> None:
        if src not in self._nodes or dst not in self._nodes:
            missing = src if src not in self._nodes else dst
            raise HetuError(f"断链现形：节点 {missing} 未立，边不可虚设")
        if src == dst:
            raise HetuError(f"自环拒绝：{src} -> {src}")
        self._edges.append((src, dst))
        if self._find_cycle() is not None:
            self._edges.pop()
            raise HetuError(f"成环拒绝：{src} -> {dst} 使图谱生成序失守")

    # ---- 校验
    def verify(self) -> tuple[bool, str]:
        """断链与成环复核（正常应恒过，供外部构造后独立验证）。"""
        for s, d in self._edges:
            if s not in self._nodes or d not in self._nodes:
                return False, f"断链现形：{s} -> {d} 引用未立节点"
        if self._find_cycle() is not None:
            return False, "成环现形：图谱生成序失守"
        return True, f"图谱自洽：{len(self._nodes)} 节点 {len(self._edges)} 边，无断链无环"

    def orphans(self) -> list[str]:
        """孤立节点：无任何关联，图谱布局时一目了然。"""
        touched = {n for e in self._edges for n in e}
        return sorted(n for n in self._nodes if n not in touched)

    def topological_order(self) -> list[str]:
        """生成序：Kahn 拓扑排序，同层按标识排序保证确定性。"""
        indeg = {n: 0 for n in self._nodes}
        for _, d in self._edges:
            indeg[d] += 1
        ready = sorted(n for n, k in indeg.items() if k == 0)
        order: list[str] = []
        while ready:
            n = ready.pop(0)
            order.append(n)
            for s, d in self._edges:
                if s == n:
                    indeg[d] -= 1
                    if indeg[d] == 0:
                        ready.append(d)
                        ready.sort()
        return order

    # ---- 只读视图
    def nodes(self) -> dict[str, object]:
        return dict(self._nodes)

    def edges(self) -> list[tuple[str, str]]:
        return list(self._edges)

    # ---- 内部
    def _find_cycle(self) -> list[str] | None:
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {n: WHITE for n in self._nodes}
        adj: dict[str, list[str]] = {n: [] for n in self._nodes}
        for s, d in self._edges:
            adj[s].append(d)
        for start in sorted(self._nodes):
            if color[start] != WHITE:
                continue
            stack = [(start, iter(sorted(adj[start])))]
            color[start] = GRAY
            while stack:
                node, it = stack[-1]
                advanced = False
                for nxt in it:
                    if color[nxt] == GRAY:
                        return [n for n, _ in stack] + [nxt]
                    if color[nxt] == WHITE:
                        color[nxt] = GRAY
                        stack.append((nxt, iter(sorted(adj[nxt]))))
                        advanced = True
                        break
                if not advanced:
                    color[node] = BLACK
                    stack.pop()
        return None

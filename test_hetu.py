"""河图谱算子测试：生成对、方位表、断链现形、成环拒绝、拓扑序。"""

import unittest

from hetu import (
    GENERATION_PAIRS,
    HetuError,
    HetuGraph,
    direction_of,
    generation_pairs,
)


class TestGenerationPairs(unittest.TestCase):
    def test_pairs_values(self):
        self.assertEqual(
            generation_pairs(),
            [(1, 6), (2, 7), (3, 8), (4, 9), (5, 10)],
        )

    def test_pairs_constant_consistent(self):
        self.assertEqual(tuple(generation_pairs()), tuple(GENERATION_PAIRS))


class TestDirectionTable(unittest.TestCase):
    def test_directions(self):
        self.assertEqual(direction_of(1), ("北", "水"))
        self.assertEqual(direction_of(6), ("北", "水"))
        self.assertEqual(direction_of(2), ("南", "火"))
        self.assertEqual(direction_of(7), ("南", "火"))
        self.assertEqual(direction_of(3), ("东", "木"))
        self.assertEqual(direction_of(8), ("东", "木"))
        self.assertEqual(direction_of(4), ("西", "金"))
        self.assertEqual(direction_of(9), ("西", "金"))
        self.assertEqual(direction_of(5), ("中", "土"))
        self.assertEqual(direction_of(10), ("中", "土"))

    def test_direction_out_of_range(self):
        for bad in (0, 11, -1, 99):
            with self.assertRaises(HetuError):
                direction_of(bad)


class TestGraphNodes(unittest.TestCase):
    def test_add_node_ok(self):
        g = HetuGraph()
        g.add_node("a", 1)
        self.assertEqual(g.nodes(), {"a": 1})

    def test_add_node_empty_id_rejected(self):
        g = HetuGraph()
        with self.assertRaises(HetuError):
            g.add_node("")

    def test_add_node_duplicate_rejected(self):
        g = HetuGraph()
        g.add_node("a", 1)
        with self.assertRaises(HetuError):
            g.add_node("a", 2)
        self.assertEqual(g.nodes()["a"], 1)  # 只增不覆盖


class TestGraphEdges(unittest.TestCase):
    def setUp(self):
        self.g = HetuGraph()
        for n in ("a", "b", "c"):
            self.g.add_node(n)

    def test_edge_ok(self):
        self.g.add_edge("a", "b")
        self.assertEqual(self.g.edges(), [("a", "b")])

    def test_dangling_reference_rejected(self):
        with self.assertRaises(HetuError) as ctx:
            self.g.add_edge("a", "ghost")
        self.assertIn("断链现形", str(ctx.exception))
        self.assertEqual(self.g.edges(), [])  # 边不可虚设

    def test_self_loop_rejected(self):
        with self.assertRaises(HetuError):
            self.g.add_edge("a", "a")
        self.assertEqual(self.g.edges(), [])

    def test_cycle_rejected_and_rolled_back(self):
        self.g.add_edge("a", "b")
        self.g.add_edge("b", "c")
        with self.assertRaises(HetuError) as ctx:
            self.g.add_edge("c", "a")
        self.assertIn("成环拒绝", str(ctx.exception))
        self.assertEqual(
            self.g.edges(), [("a", "b"), ("b", "c")]
        )  # 回滚：成环边不入账


class TestVerifyAndOrphans(unittest.TestCase):
    def test_empty_graph_verify(self):
        ok, _ = HetuGraph().verify()
        self.assertTrue(ok)

    def test_verify_counts(self):
        g = HetuGraph()
        g.add_node("a")
        g.add_node("b")
        g.add_edge("a", "b")
        ok, detail = g.verify()
        self.assertTrue(ok)
        self.assertIn("2 节点", detail)
        self.assertIn("1 边", detail)

    def test_orphans(self):
        g = HetuGraph()
        for n in ("a", "b", "c"):
            g.add_node(n)
        g.add_edge("a", "b")
        self.assertEqual(g.orphans(), ["c"])


class TestTopologicalOrder(unittest.TestCase):
    def test_order_respects_edges(self):
        g = HetuGraph()
        for n in ("a", "b", "c"):
            g.add_node(n)
        g.add_edge("c", "a")
        g.add_edge("a", "b")
        order = g.topological_order()
        self.assertLess(order.index("c"), order.index("a"))
        self.assertLess(order.index("a"), order.index("b"))

    def test_order_deterministic(self):
        def build():
            g = HetuGraph()
            for n in ("n3", "n1", "n2", "n4"):
                g.add_node(n)
            g.add_edge("n2", "n4")
            return g.topological_order()

        self.assertEqual(build(), build())
        self.assertEqual(build(), ["n1", "n2", "n3", "n4"])


if __name__ == "__main__":
    unittest.main()

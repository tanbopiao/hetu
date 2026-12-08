# hetu · Hetu (The River Chart)

[中文](README.md) | English

> Taixuan numerical spectrum · Batch 4 ｜ Genesis seed v1

Hetu — "the river brought forth the chart" (the origin of numbers).

**Positioning**: a graph (directed acyclic graph) operator in the lineage of spectrum repositories (taixuan → taichu → … → taiji → liangyi → hetu → luoshu → xiantian).
**Growth discipline**: follows the lineage rule "append-only, never overwrite"; the operator named by this repository is in the automated evolution loop.
**Wording**: "eternal autonomy" is stated faithfully as *sustainable and pausable*.

## Name semantics and engineering mapping

Hetu says "generation is ordered, numbers are never fabricated" — heaven-one births water, earth-six completes it; generating and completing numbers pair one to one. As engineering semantics, this is a graph (DAG):

| Hetu semantics | Engineering semantics | Operator |
|---|---|---|
| Ordered generation (generating numbers first, completing numbers after, in unbroken sequence) | DAG topological order, deterministic sorting within a layer | `HetuGraph.topological_order()` |
| Broken links surface (citing a number never established; edges cannot be fabricated) | Edge reference validation; dangling references rejected | `HetuGraph.add_edge()` |
| Append-only (a number once placed is never re-placed) | Duplicate node names rejected | `HetuGraph.add_node()` |
| Cycles refused (generation never runs backwards) | Adding a cycle is rejected and rolled back | `HetuGraph.add_edge()` |
| Generation pairs (one-six, two-seven, three-eight, four-nine, five-ten) | Minimal verifiable graph sample | `generation_pairs()` |
| Direction table (each number in its place) | Lookup-table validation; out-of-place rejected | `direction_of()` |

## Quick start

Pure standard library, zero dependencies, Python 3.9+.

```bash
# Self-check (all six assertions green)
python hetu_cli.py self

# Demo: generation pairs → build graph → topological order → broken-link / cycle surfacing
python hetu_cli.py demo

# Unit tests
python -m unittest discover -s . -p "test_*.py"

# Example script
python examples/demo.py
```

```python
from hetu import HetuGraph, direction_of, generation_pairs

g = HetuGraph()
g.add_node("生1")
g.add_node("成6")
g.add_edge("生1", "成6")     # broken links surface: citing an unestablished node is rejected
ok, detail = g.verify()      # graph self-consistency check
order = g.topological_order()  # generation order
```

(Node names such as `"生1"` are kept as-is from the Chinese docs.)

## The six pieces

- `hetu.py` — core operator: generation pairs / direction table / graph (DAG)
- `test_hetu.py` — unit tests (15 cases)
- `hetu_cli.py` — CLI: `self` check / `demo`
- `examples/demo.py` — example script
- `tests/regression.md` — regression notes (R1–R3)
- `README.md` — this file

## Why keep it, and how to use it

- **Value**: the Hetu generation pairs are the smallest verifiable sample of *ordered generation* — five generating/completing pairs, each number in its place, naturally forming graph nodes and edges. All three disciplines (broken links surface, cycles refused, append-only) are assertable in the graph operator.
- **How to use**: complementary within the spectrum — luoshu (conservation checks), taiji (balance sequences) and guinie (quality gates) each hold one meaning; hetu provides the graph-semantics foundation that downstream repositories can reuse for topological-order and dependency-validation operators.

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Official site</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->

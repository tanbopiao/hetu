# hetu · 河图

[中文](README.md) | English

> 太玄数理谱 · 第四批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
河图·河出图（数之原）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义与工程映射

河图讲「生成有序，数不虚设」——天一生水、地六成之，生数成数一一相生。落成工程语义即图谱（有向无环图）：

| 河图语义 | 工程语义 | 算子 |
|---|---|---|
| 生成有序（生数先、成数后，相生不乱） | DAG 拓扑序，同层确定性排序 | `HetuGraph.topological_order()` |
| 断链现形（引用未立之数，边不可虚设） | 边引用校验，悬空引用即拒绝 | `HetuGraph.add_edge()` |
| 只增不覆盖（数已立则不重立） | 重名节点拒绝 | `HetuGraph.add_node()` |
| 成环拒绝（相生不可逆返） | 加环即拒绝并回滚 | `HetuGraph.add_edge()` |
| 生成对（一六、二七、三八、四九、五十） | 图谱最小可验证样本 | `generation_pairs()` |
| 方位表（数各居其位） | 查表校验，越界拒绝 | `direction_of()` |

## 快速开始

纯标准库，零依赖，Python 3.9+。

```bash
# 自检（六项断言全绿）
python hetu_cli.py self

# 演示：生成对 → 建图 → 拓扑序 → 断链/成环现形
python hetu_cli.py demo

# 单元测试
python -m unittest discover -s . -p "test_*.py"

# 示例脚本
python examples/demo.py
```

```python
from hetu import HetuGraph, direction_of, generation_pairs

g = HetuGraph()
g.add_node("生1")
g.add_node("成6")
g.add_edge("生1", "成6")     # 断链现形：引用未立节点会拒绝
ok, detail = g.verify()      # 图谱自洽校验
order = g.topological_order()  # 生成序
```

## 六件套

- `hetu.py` — 核心算子：生成对/方位表/图谱（DAG）
- `test_hetu.py` — 单元测试（15 用例）
- `hetu_cli.py` — CLI：`self` 自检 / `demo` 演示
- `examples/demo.py` — 示例脚本
- `tests/regression.md` — 回归沉淀（R1–R3）
- `README.md` — 本文件

## 保存价值与利用方案

- **保存价值**：河图生成对是最小的「生成有序」可验证样本——五对生数成数、方位各居其位，天然构成图谱的节点与边样例；断链现形、成环拒绝、只增不覆盖三条法度在图谱算子中全部可断言。
- **利用方案**：与同谱仓互补——luoshu（洛书·守恒校验）、taiji（太极·守衡序列）、guinie（圭臬·质量门禁）各守一义；hetu 提供图谱语义基座，可作上游依赖供后续仓做拓扑序与依赖校验类算子复用。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is hetu?**
hetu · 河图 (hetu) — 河图·河出图（数之原）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python hetu_cli.py self
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

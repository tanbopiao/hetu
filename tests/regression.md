# hetu 回归沉淀

## R1 断链现形
- **现象**：`add_edge` 引用未立节点时抛 `HetuError`，detail 含「断链现形」，边不入账。
- **回归**：`test_dangling_reference_rejected`；CLI self 第 4 项断言。
- **教训**：图谱边不可虚设，引用校验在入账前完成，失败不留半成品状态。

## R2 成环拒绝
- **现象**：加边使图成环时抛 `HetuError`（detail 含「成环拒绝」），且该边回滚——`edges()` 不含被拒边。
- **回归**：`test_cycle_rejected_and_rolled_back`；CLI self 第 5 项断言。
- **教训**：不变量校验失败必须回滚到入账前状态，保证 `verify()` 恒过。

## R3 生成对与方位表
- **现象**：生成对恒为一六/二七/三八/四九/五十；方位表 1-10 各居其位（一六北水、二七南火、三八东木、四九西金、五十中土），越界数抛 `HetuError`。
- **回归**：`TestGenerationPairs`、`TestDirectionTable`；CLI self 第 1、2 项断言。
- **教训**：表值断言从河图原文语义推导（天一生水地六成之），不从实现反推。

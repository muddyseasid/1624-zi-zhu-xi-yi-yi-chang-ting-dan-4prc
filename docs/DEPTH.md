# 业务模块与回归证据

AI/ML / 传统ML · 中型

## 功能模块

| 编号 | 业务模块 | 交付内容 | 核心文件 | 测试文件 |
| --- | --- | --- | --- | --- |
| M1 | `wash_sessions` | 验签、换版与隔离 | `src/washtriage/wash_sessions/contracts.py` `src/washtriage/wash_sessions/parsing.py` `src/washtriage/wash_sessions/service.py` | `tests/test_wash_sessions.py` |
| M2 | `fault_confirmations` | 按可见时点冻结样本和结果 | `src/washtriage/fault_confirmations/contracts.py` `src/washtriage/fault_confirmations/revisions.py` `src/washtriage/fault_confirmations/service.py` | `tests/test_fault_confirmations.py` |
| M3 | `wash_fingerprint` | 形成训练与当班共用的领域特征 | `src/washtriage/wash_fingerprint/contracts.py` `src/washtriage/wash_fingerprint/indicators.py` `src/washtriage/wash_fingerprint/service.py` | `tests/test_wash_fingerprint.py` |
| M4 | `cycle_forest` | 估计业务结果并输出本地归因 | `src/washtriage/cycle_forest/contracts.py` `src/washtriage/cycle_forest/estimator.py` `src/washtriage/cycle_forest/service.py` | `tests/test_cycle_forest.py` |
| M5 | `maintenance_replay` | 逐窗校准并与历史基线比较 | `src/washtriage/maintenance_replay/contracts.py` `src/washtriage/maintenance_replay/calibration.py` `src/washtriage/maintenance_replay/service.py` | `tests/test_maintenance_replay.py` |
| M6 | `machine_mix` | 识别缺测、未建档与分布变动 | `src/washtriage/machine_mix/contracts.py` `src/washtriage/machine_mix/distribution.py` `src/washtriage/machine_mix/service.py` | `tests/test_machine_mix.py` |
| M7 | `drain_service` | 按业务规则锁定和分派资源 | `src/washtriage/drain_service/contracts.py` `src/washtriage/drain_service/domain.py` `src/washtriage/drain_service/service.py` | `tests/test_drain_service.py` |
| M8 | `washer_handoff` | 按版本发布、导出、回查与对账 | `src/washtriage/washer_handoff/contracts.py` `src/washtriage/washer_handoff/storage.py` `src/washtriage/washer_handoff/service.py` | `tests/test_washer_handoff.py` |

## 高风险边界

| 编号 | 可观察后果 | 处理位置 | 回归用例 |
| --- | --- | --- | --- |
| TRAP-14 | 同版互斥读数隔离后继续处理其他单据 | `src/washtriage/fault_confirmations/service.py` | `tests/test_fault_confirmations.py::test_exact_resends_and_conflicts` |
| TRAP-19 | 单据锁定优先于排队和默认动作 | `src/washtriage/drain_service/service.py` | `tests/test_drain_service.py::test_locked_cannot_book` |
| TRAP-23 | 可见日等于截止的单据属于下一个窗口 | `src/washtriage/fault_confirmations/service.py` | `tests/test_fault_confirmations.py::test_at_cut_is_future` |
| TRAP-26 | 陈旧发布请求保留已生效的派工版 | `src/washtriage/washer_handoff/service.py` | `tests/test_washer_handoff.py::test_stale_leaves_head` |
| TRAP-32 | 恒定训练轴避免除零和新偏移误放 | `src/washtriage/wash_fingerprint/service.py` | `tests/test_wash_fingerprint.py::test_constant_axis` |
| TRAP-42 | 未来修订绝不替换前序训练证据 | `src/washtriage/fault_confirmations/service.py` | `tests/test_fault_confirmations.py::test_late_revision_cannot_revise_past` |
| TRAP-43 | 回放没有正例时说明指标不可定义 | `src/washtriage/maintenance_replay/service.py` | `tests/test_maintenance_replay.py::test_no_positive_average_precision` |
| TRAP-44 | 未建档片区会拒识，异常流量高时禁止发布 | `src/washtriage/machine_mix/service.py` | `tests/test_machine_mix.py::test_unseen_blocks_when_majority` |
| TRAP-53 | 批中相邻样本不改变单条评分 | `src/washtriage/cycle_forest/service.py` | `tests/test_cycle_forest.py::test_point_invariance` |
| TRAP-54 | 账簿参数变化会改变模型摘要并重算 | `src/washtriage/cycle_forest/service.py` | `tests/test_cycle_forest.py::test_fitted_signature_tracks_source` |

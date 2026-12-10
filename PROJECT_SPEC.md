# Membership Peel 算法规格

输入两端无符号 64 位整数样本 ID，每端按集合去重。双方采用相同的桶数、散列参数和种子；减去两个草图后从纯桶剥离，回执区分仅在左端与仅在右端的项。残留或预算超出时返回失败，拒绝提交部分差异。哈希校对属于概率检测，完整回退可直接比较原集合。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `membershippeel/addresses.py` | 实现 `addresses` 对应的运算。 |
| `membershippeel/balance.py` | 实现 `balance` 对应的运算。 |
| `membershippeel/cell.py` | 实现 `Cell` 对应的运算。 |
| `membershippeel/change.py` | 实现 `change` 对应的运算。 |
| `membershippeel/checksum.py` | 实现 `check` 对应的运算。 |
| `membershippeel/decode.py` | 实现 `decode` 对应的运算。 |
| `membershippeel/difference.py` | 实现 `difference` 对应的运算。 |
| `membershippeel/encoding.py` | 实现 `encode` 对应的运算。 |
| `membershippeel/exact.py` | 实现 `exact` 对应的运算。 |
| `membershippeel/fingerprint.py` | 实现 `fingerprint` 对应的运算。 |
| `membershippeel/handoff.py` | 实现 `handoff` 对应的运算。 |
| `membershippeel/hashing.py` | 实现 `hashed` 对应的运算。 |
| `membershippeel/identifiers.py` | 实现 `keys` 对应的运算。 |
| `membershippeel/merge.py` | 实现 `merge` 对应的运算。 |
| `membershippeel/partition.py` | 实现 `partition` 对应的运算。 |
| `membershippeel/patch.py` | 实现 `apply_left` 对应的运算。 |
| `membershippeel/purity.py` | 实现 `pure` 对应的运算。 |
| `membershippeel/queue.py` | 实现 `Queue` 对应的运算。 |
| `membershippeel/reconcile.py` | 实现 `reconcile` 对应的运算。 |
| `membershippeel/residual.py` | 实现 `residual` 对应的运算。 |
| `membershippeel/resilience.py` | 实现 `residual_if_erased` 对应的运算。 |
| `membershippeel/result.py` | 实现 `Difference` 对应的运算。 |
| `membershippeel/retry.py` | 实现 `retry` 对应的运算。 |
| `membershippeel/setup.py` | 实现 `Layout` 对应的运算。 |
| `membershippeel/sharded.py` | 实现 `sharded` 对应的运算。 |
| `membershippeel/sizing.py` | 实现 `candidates` 对应的运算。 |
| `membershippeel/table.py` | 实现 `Sketch` 对应的运算。 |
| `membershippeel/telemetry.py` | 实现 `occupancy` 对应的运算。 |
| `membershippeel/trials.py` | 实现 `trials` 对应的运算。 |
| `membershippeel/verification.py` | 实现 `verify` 对应的运算。 |

## 可分区的自适应集合对账

协议以稳定哈希划分相同前缀，依次尝试有符号草图剥离、拆分子范围或精确叶回退，再核对根摘要。

独立限制探测、深度和精确披露量。当摘要不能核对时不交付完整差异。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m membershippeel.demo resolve_sketch_patch` | 用探测草图生成并验证差集 |
| `python3 -m membershippeel.demo exact_leaf_disclosure` | 有披露上限的精确叶对账 |
| `python3 -m membershippeel.demo halt_incomplete_patch` | 耗尽探测配额时拒绝发布不完整差异 |
| `python3 -m membershippeel.demo reconcile_digest_only` | 摘要相等时跳过集合披露 |

| 模块 | 职责 |
| --- | --- |
| `membershippeel/prefixes.py` | 根据规范哈希定义前缀切分与子范围 |
| `membershippeel/offers.py` | 提供端点样本、分区摘要和草图报价 |
| `membershippeel/range_session.py` | 在探测与披露预算下调度对账并核对摘要 |

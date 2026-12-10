# Membership Peel

用可逆差异草图对齐两个训练摄取方的样本 ID 集合，返回有符号缺失 ID 或不可完解状态。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q membershippeel
python3 -m membershippeel.demo all
```

## Python 接口

```python
from membershippeel import Layout, reconcile, verify
result = reconcile(Layout(96, salt=26), (0, 1, 7), (0, 2, 7))
assert verify((0, 1, 7), (0, 2, 7), result)
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m membershippeel.demo subtract` | 用相同散列参数相减得到双向差异 |
| `python3 -m membershippeel.demo peel` | 按单元素桶逐层回收差异 ID |
| `python3 -m membershippeel.demo failure` | 报告未剥残留而禁止接受部分差异 |
| `python3 -m membershippeel.demo partition` | 固定桶参数下分区并行重建差异 |
| `python3 -m membershippeel.demo verify` | 与原集合的精确差和回执核对 |
| `python3 -m membershippeel.demo size` | 按种子和容量统计对账成功区间 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。

## 可分区的自适应集合对账

协议以稳定哈希划分相同前缀，依次尝试有符号草图剥离、拆分子范围或精确叶回退，再核对根摘要。

独立限制探测、深度和精确披露量。当摘要不能核对时不交付完整差异。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m membershippeel.demo resolve_sketch_patch` | 用探测草图生成并验证差集 |
| `python3 -m membershippeel.demo exact_leaf_disclosure` | 有披露上限的精确叶对账 |
| `python3 -m membershippeel.demo halt_incomplete_patch` | 耗尽探测配额时拒绝发布不完整差异 |
| `python3 -m membershippeel.demo reconcile_digest_only` | 摘要相等时跳过集合披露 |

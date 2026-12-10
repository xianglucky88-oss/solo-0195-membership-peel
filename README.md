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

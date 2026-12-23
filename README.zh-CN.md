# Panel Sentinel：面板数据体检

在回归或效率分析之前检查 CSV：重复的企业—年份记录、缺失值、缺少年份、
非有限数、范围异常、声明的单位混用，以及企业内部没有变化的变量。
负利润可明确允许，百分比和金额单位由配置声明，不靠猜测。

```sh
python -m pip install .
panel-sentinel examples/clean.csv --schema examples/schema.json
panel-sentinel examples/broken.csv --schema examples/schema.json
python -m unittest discover -s tests -v
```

Python 3.10 以上，无运行时第三方依赖。两个示例均为模拟数据，分别演示通过和失败。
`--strict` 将缺少年份、无组内变化等警告也作为失败；`--output report.json` 保存报告。
输出路径不得指向输入 CSV 或配置文件，以免覆盖被检查的数据或规则。

工具不自动填补、删行或修改原始数据，也不计算 DEA、MSBM 或因果效应。
无组内变化只是检查提示，不等于论文结论或统计检验。配置中可添加可选的
`"entities": ["synthetic_A", "synthetic_B"]`，声明独立核验过的预期企业名单。
完全缺失的企业及其缺少年份会产生警告，`--strict` 会返回失败；名单外的企业为错误。
不提供名单时，只检查实际出现的企业。企业名称区分大小写、去除首尾空格；
实际企业数不包含完全缺失的企业。报告记录数据和配置摘要，方便追踪版本。

MIT 开源。详细字段见 [设计文档](docs/design.md)。

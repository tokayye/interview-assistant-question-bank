# 给 Muse 的题库交付要求 v1

你负责题目内容、分类、来源核实与去重。按 example.json 的结构交付，每个专题、每种语言一个 UTF-8 无 BOM 的标准 JSON 文件。命名为 bankId.json，例如 redis-zh-cn.json。示例仅演示格式，不计入交付题量。只交数据，不用做服务器、向量、数据库或 Android 代码。

## 文件

- schemaVersion 固定为整数 1。bankId 为稳定的题库标识，只用小写英文字母、数字、连字符，最长 64 字符。
- version 为正整数，首次为 1，同一题库每次内容更新递增。title 是展示名称，language 用 zh-CN 或 en，questions 是非空题目数组。
- 每次交付完整快照，不交增量。已删除题目的 ID 不再复用。单包最大 10 MiB，超出按子专题拆分。

## 每题必填

| 字段 | 规则 |
| --- | --- |
| id | 全库唯一且稳定，格式同 bankId，推荐含专题和语言前缀。改答案、排序、改标题时不换 ID |
| type | technical 技术问答、coding 编程、sql 数据库题、system_design 系统设计、behavioral 行为题、scenario 情景题，六选一 |
| difficulty | easy、medium、hard 三选一 |
| tags | 1–12 个具体技术或能力标签，不重复 |
| question | 一道能独立理解的问题，写清必要条件 |
| answer | 完整参考答案，支持纯文本或 Markdown。编程题写明思路、代码、复杂度及边界，SQL 题说明方言和表结构，行为题给出答题框架，不虚构个人经历 |
| keyPoints | 1–8 条可独立核对的评分点，每条一个事实或判断标准 |
| source | 自行编写填 {"kind":"original"}。改编或转载填 {"kind":"licensed","title":"原作名","url":"https://…","license":"许可名称或授权说明","attribution":"署名与改动说明"}。只提交确认允许再分发的内容，注明出处不能替代授权 |

## 每题选填

- aliases 为同一问题的不同问法，最多 10 条。技术缩写可以放到 tags。不同问法不要拆成重复的题。
- followUps 为深入追问的字符串数组，最多 5 条。需要独立答案和评分的追问另建完整题目。
- references 为核对技术事实的公开 HTTPS 文档链接数组，最多 10 条。参考链接与内容授权分开记录。
- 选填项没有内容就省略或填空数组。不要填 null，不交 HTML 页面、账号、密钥或个人简历。

先交 10 条跨题型样本供核对，再批量整理。每次交付运行 Python 3.10+ 命令 `python validate.py redis-zh-cn.json java-zh-cn.json`，可一次传多个文件。校验器检查格式、跨文件 ID 及同语言重复题干，不判定内容正确性、近义重复或授权有效性。正式文件名需与 bankId 对应。

这是离线数据交换格式。远程 RAG 接口保持原样，App 负责后续导入、索引、检索及更新校验。

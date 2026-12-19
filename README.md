# Interview Assistant Question Bank

[![GitHub stars](https://img.shields.io/github/stars/tokayye/interview-assistant-question-bank?style=social)](https://github.com/tokayye/interview-assistant-question-bank/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

如果这个题库对你有帮助，欢迎点个 Star ⭐ 支持一下！

InterviewAssistantAndroid 的独立开源面试题库。本仓库只维护结构化题目数据，不包含 Android 代码，也不提供数据库、向量服务、Embedding 服务或 RAG 服务器；客户端自行完成导入、本地索引与检索。

## 当前状态

当前共 **558 道原创题**，覆盖 `technical`、`coding`、`sql`、`system_design`、`behavioral`、`scenario` 六种题型。题库按技术分类持续扩充；历史知识点只保留覆盖范围，题目与答案均独立原创编写。

| 文件 | 分类 | 题数 |
| --- | --- | ---: |
| `data/ai-application-zh-cn.json` | AI 应用开发 | 103 |
| `data/algorithms-zh-cn.json` | 算法与数据结构 | 2 |
| `data/behavioral-zh-cn.json` | 行为面试 | 9 |
| `data/career-zh-cn.json` | 简历、谈薪与自我介绍 | 6 |
| `data/collections-zh-cn.json` | Java 集合与数据结构 | 23 |
| `data/computer-network-zh-cn.json` | 计算机网络 | 26 |
| `data/concurrency-zh-cn.json` | Java 并发编程 | 49 |
| `data/design-patterns-zh-cn.json` | 常见设计模式 | 11 |
| `data/elasticsearch-zh-cn.json` | Elasticsearch | 8 |
| `data/java-zh-cn.json` | Java 核心与并发 | 50 |
| `data/jvm-zh-cn.json` | JVM | 33 |
| `data/linux-zh-cn.json` | Linux | 14 |
| `data/message-queue-zh-cn.json` | 消息队列中间件 | 26 |
| `data/microservices-zh-cn.json` | Spring Cloud 微服务 | 30 |
| `data/mybatis-zh-cn.json` | MyBatis 与 MyBatis-Plus | 12 |
| `data/mysql-zh-cn.json` | MySQL 与 SQL | 36 |
| `data/netty-zh-cn.json` | Netty | 9 |
| `data/redis-zh-cn.json` | Redis 缓存实践 | 36 |
| `data/scenario-zh-cn.json` | 场景题 | 22 |
| `data/spring-zh-cn.json` | Spring 与 Spring Boot | 52 |
| `data/system-design-zh-cn.json` | 系统设计 | 1 |

`docs/example.json` 仅演示格式，不计入正式题量，客户端不应导入 `docs/` 下的示例文件。

## 数据约定

- 每个技术分类、每种语言使用一个 UTF-8 无 BOM 的 JSON 文件，文件名与 `bankId` 对应，例如 `data/redis-zh-cn.json`。
- `schemaVersion` 固定为整数 `1`；每个题库首次发布的 `version` 为 `1`，内容更新时递增，并交付完整快照。
- 每道题的 `id` 在全部题库中唯一且稳定。修改答案、排序或标题时不更换 ID，已删除题目的 ID 不再复用。
- 每道题包含题型、难度、标签、题目、参考答案、评分要点和来源；尽量补充同义问法与深入追问。
- 答案支持 Markdown 与代码块。算法题包含解题思路、代码、时间复杂度和空间复杂度；SQL 题注明方言与表结构；行为题提供答题框架，不虚构个人经历。
- 正式题目只使用原创或明确允许再分发的内容。改编或转载内容必须在 `source` 中保留原作、链接、许可与署名改动说明；技术事实参考链接单独放在 `references` 中。

完整字段规则见 [`docs/data-format.md`](docs/data-format.md)，格式示例见 [`docs/example.json`](docs/example.json)。

## 校验

需要 Python 3.10 或更高版本。在仓库根目录运行：

```bash
python validate.py data/*.json
```

校验器检查 JSON 格式、字段与取值、跨文件 `bankId` 和题目 ID 唯一性，以及同语言重复题干。它不判断答案正确性、近义重复或授权有效性，这些仍需人工核对。

## 授权

本仓库内容采用 [MIT License](LICENSE) 发布。每道题的 `source` 字段仍会单独记录其来源；如未来引入第三方授权内容，将同时保留该内容要求的授权与署名信息。

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=tokayye/interview-assistant-question-bank&type=Date)](https://star-history.com/#tokayye/interview-assistant-question-bank&Date)

# 欢迎使用 GraphRAG

👉 [微软研究博客文章](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/) <br/>
👉 [GraphRAG Arxiv论文](https://arxiv.org/pdf/2404.16130)

<p align="center">
<img src="img/GraphRag-Figure1.jpg" alt="图1：使用GPT-4 Turbo从私有数据集构建的LLM生成知识图谱。" width="450" align="center" />
</p>
<p align="center">
图1：使用GPT-4 Turbo构建的LLM生成知识图谱。
</p>

GraphRAG是一种结构化、分层的检索增强生成(RAG)方法，与使用纯文本片段的朴素语义搜索方法相对。GraphRAG过程包括从原始文本中提取知识图谱、构建社区层次结构、为这些社区生成摘要，然后在执行基于RAG的任务时利用这些结构。

要了解更多关于GraphRAG以及它如何增强您的语言模型对私有数据的推理能力，请访问[微软研究博客文章](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)。

## GraphRAG入门 🚀

要开始使用GraphRAG，请查看[_入门指南_](get_started_zh.md)。
要深入了解主要子系统，请访问[索引器](index/overview.md)和[查询](query/overview.md)包的文档页面。

## GraphRAG vs 基线RAG 🔍

检索增强生成(RAG)是一种使用真实世界信息改进LLM输出的技术。这种技术是大多数基于LLM的工具的重要组成部分，大多数RAG方法使用向量相似性作为搜索技术，我们称之为_基线RAG_。GraphRAG使用知识图谱在对复杂信息进行推理时提供问答性能的显著改进。RAG技术在帮助LLM推理_私有数据集_（LLM未经训练且从未见过的数据，如企业的专有研究、商业文档或通信）方面显示出了希望。_基线RAG_被创建来帮助解决这个问题，但我们观察到基线RAG表现非常差的情况。例如：

- 基线RAG难以连接各点。当回答问题需要通过共享属性遍历不同信息片段以提供新的综合见解时，就会发生这种情况。
- 当被要求全面理解大型数据集合或甚至单个大型文档的总结语义概念时，基线RAG表现不佳。

为了解决这个问题，技术社区正在努力开发扩展和增强RAG的方法。微软研究院的新方法GraphRAG基于输入语料库创建知识图谱。该图谱与社区摘要和图机器学习输出一起，用于在查询时增强提示。GraphRAG在回答上述两类问题方面显示出显著改进，展现出超越以前应用于私有数据集的其他方法的智能或掌握程度。

## GraphRAG过程 🤖

GraphRAG建立在我们之前的[研究](https://www.microsoft.com/en-us/worklab/patterns-hidden-inside-the-org-chart)和使用图机器学习的[工具](https://github.com/graspologic-org/graspologic)基础上。GraphRAG过程的基本步骤如下：

### 索引

- 将输入语料库切分为一系列TextUnits，作为其余过程的可分析单元，并在我们的输出中提供细粒度引用。
- 从TextUnits中提取所有实体、关系和关键声明。
- 使用[Leiden技术](https://arxiv.org/pdf/1810.08473.pdf)对图进行分层聚类。要直观地看到这一点，请查看上面的图1。每个圆圈是一个实体（例如，人、地点或组织），大小代表实体的度数，颜色代表其社区。
- 自底向上生成每个社区及其组成部分的摘要。这有助于对数据集的整体理解。

### 查询

在查询时，这些结构用于在回答问题时为LLM上下文窗口提供材料。主要查询模式包括：

- [_全局搜索_](query/global_search.md)通过利用社区摘要来推理关于语料库的整体问题。
- [_本地搜索_](query/local_search.md)通过扩展到其邻居和相关概念来推理特定实体。
- [_DRIFT搜索_](query/drift_search.md)通过扩展到其邻居和相关概念来推理特定实体，但增加了社区信息的上下文。

### 提示调优

使用_GraphRAG_处理您的数据可能无法立即获得最佳结果。
我们强烈建议按照文档中的[提示调优指南](prompt_tuning/overview.md)来微调您的提示。

## 版本控制

请参阅[重大变更](https://github.com/microsoft/graphrag/blob/main/breaking-changes.md)文档，了解我们对项目版本控制的方法说明。

*在小版本升级之间始终运行 `graphrag init --root [path] --force` 以确保您拥有最新的配置格式。如果您想避免重新索引先前的数据集，请在主版本升级之间运行提供的迁移笔记本。请注意，这将覆盖您的配置和提示，因此如有必要请备份。*
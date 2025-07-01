# GraphRAG

👉 [微软研究博客文章](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)<br/>
👉 [阅读文档](https://microsoft.github.io/graphrag)<br/>
👉 [GraphRAG Arxiv论文](https://arxiv.org/pdf/2404.16130)

<div align="left">
  <a href="https://pypi.org/project/graphrag/">
    <img alt="PyPI - Version" src="https://img.shields.io/pypi/v/graphrag">
  </a>
  <a href="https://pypi.org/project/graphrag/">
    <img alt="PyPI - Downloads" src="https://img.shields.io/pypi/dm/graphrag">
  </a>
  <a href="https://github.com/microsoft/graphrag/issues">
    <img alt="GitHub Issues" src="https://img.shields.io/github/issues/microsoft/graphrag">
  </a>
  <a href="https://github.com/microsoft/graphrag/discussions">
    <img alt="GitHub Discussions" src="https://img.shields.io/github/discussions/microsoft/graphrag">
  </a>
</div>

## 概述

GraphRAG项目是一个数据管道和转换套件，旨在利用大型语言模型(LLM)的强大功能从非结构化文本中提取有意义的结构化数据。

要了解更多关于GraphRAG以及它如何增强您的LLM对私有数据的推理能力，请访问<a href="https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/" target="_blank">微软研究博客文章。</a>

## 快速开始

要开始使用GraphRAG系统，我们建议尝试[命令行快速入门](https://microsoft.github.io/graphrag/get_started/)。

## 仓库指导

本仓库展示了一种使用知识图谱内存结构来增强LLM输出的方法。请注意，提供的代码仅作为演示，并非微软官方支持的产品。

⚠️ *警告：GraphRAG索引可能是一个昂贵的操作，请阅读所有文档以了解过程和涉及的成本，并从小规模开始。*

## 深入了解

- 要了解我们的贡献指南，请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)
- 要开始开发 _GraphRAG_，请参阅 [DEVELOPING.md](./DEVELOPING.md)
- 在[GitHub讨论区](https://github.com/microsoft/graphrag/discussions)加入对话并提供反馈！

## 提示调优

使用 _GraphRAG_ 处理您的数据可能无法立即获得最佳结果。
我们强烈建议按照文档中的[提示调优指南](https://microsoft.github.io/graphrag/prompt_tuning/overview/)来微调您的提示。

## 版本控制

请参阅[重大变更](./breaking-changes.md)文档，了解我们对项目版本控制的方法说明。

*在小版本升级之间始终运行 `graphrag init --root [path] --force` 以确保您拥有最新的配置格式。如果您想避免重新索引先前的数据集，请在主版本升级之间运行提供的迁移笔记本。请注意，这将覆盖您的配置和提示，因此如有必要请备份。*

## 负责任AI常见问题

参见 [RAI_TRANSPARENCY.md](./RAI_TRANSPARENCY.md)

- [什么是GraphRAG？](./RAI_TRANSPARENCY.md#what-is-graphrag)
- [GraphRAG能做什么？](./RAI_TRANSPARENCY.md#what-can-graphrag-do)
- [GraphRAG的预期用途是什么？](./RAI_TRANSPARENCY.md#what-are-graphrags-intended-uses)
- [GraphRAG是如何评估的？使用什么指标来衡量性能？](./RAI_TRANSPARENCY.md#how-was-graphrag-evaluated-what-metrics-are-used-to-measure-performance)
- [GraphRAG的局限性是什么？用户在使用系统时如何最小化GraphRAG局限性的影响？](./RAI_TRANSPARENCY.md#what-are-the-limitations-of-graphrag-how-can-users-minimize-the-impact-of-graphrags-limitations-when-using-the-system)
- [哪些操作因素和设置允许有效和负责任地使用GraphRAG？](./RAI_TRANSPARENCY.md#what-operational-factors-and-settings-allow-for-effective-and-responsible-use-of-graphrag)

## 商标

本项目可能包含项目、产品或服务的商标或徽标。使用微软商标或徽标的授权使用须遵守并必须遵循
[微软商标和品牌指南](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general)。
在本项目的修改版本中使用微软商标或徽标不得引起混淆或暗示微软赞助。
任何第三方商标或徽标的使用都受这些第三方政策的约束。

## 隐私

[微软隐私声明](https://privacy.microsoft.com/en-us/privacystatement)
# 入门指南

## 系统要求

[Python 3.10-3.12](https://www.python.org/downloads/)

要开始使用GraphRAG系统，您有几个选择：

👉 [从pypi安装](https://pypi.org/project/graphrag/)。 <br/>
👉 [从源代码使用](developing.md)<br/>

以下是使用GraphRAG系统的简单端到端示例，使用从pypi安装的选项。

它展示了如何使用系统索引一些文本，然后使用索引数据回答有关文档的问题。

# 安装 GraphRAG

```bash
pip install graphrag
```

# 运行索引器

我们需要设置一个数据项目和一些初始配置。首先让我们准备一个示例数据集：

```sh
mkdir -p ./ragtest/input
```

从可信来源获取查尔斯·狄更斯的《圣诞颂歌》副本：

```sh
curl https://www.gutenberg.org/cache/epub/24022/pg24022.txt -o ./ragtest/input/book.txt
```

## 设置工作空间变量

要初始化您的工作空间，首先运行 `graphrag init` 命令。
由于我们在上一步中已经配置了名为 `./ragtest` 的目录，请运行以下命令：

```sh
graphrag init --root ./ragtest
```

这将在 `./ragtest` 目录中创建两个文件：`.env` 和 `settings.yaml`。

- `.env` 包含运行GraphRAG管道所需的环境变量。如果您检查该文件，您会看到定义了一个环境变量，
  `GRAPHRAG_API_KEY=<API_KEY>`。将 `<API_KEY>` 替换为您自己的OpenAI或Azure API密钥。
- `settings.yaml` 包含管道的设置。您可以修改此文件来更改管道的设置。
  <br/>

### 使用 OpenAI

如果在OpenAI模式下运行，您只需要在 `.env` 文件中使用您的OpenAI API密钥更新 `GRAPHRAG_API_KEY` 的值。

### 使用 Azure OpenAI

除了设置您的API密钥外，Azure OpenAI用户还应在settings.yaml文件中设置以下变量。要找到适当的部分，只需搜索 `models:` 根配置；您应该看到两个部分，一个用于默认聊天端点，一个用于默认嵌入端点。以下是添加到聊天模型配置的示例：

```yaml
type: azure_openai_chat # 或嵌入使用 azure_openai_embedding
api_base: https://<instance>.openai.azure.com
api_version: 2024-02-15-preview # 您可以为其他版本自定义此设置
deployment_name: <azure_model_deployment_name>
```

#### 在Azure上使用托管身份验证
要使用托管身份验证，请在您的模型配置中添加一个额外的值，并注释掉或删除api_key行：

```yaml
auth_type: azure_managed_identity # 默认auth_type是api_key
# api_key: ${GRAPHRAG_API_KEY}
```

您还需要使用 [az login](https://learn.microsoft.com/en-us/cli/azure/authenticate-azure-cli) 登录并选择包含您的端点的订阅。

## 运行索引管道

最后我们将运行管道！

```sh
graphrag index --root ./ragtest
```

![从CLI执行的管道](img/pipeline-running.png)

此过程需要一些时间来运行。这取决于您的输入数据大小、您使用的模型以及正在使用的文本块大小（这些可以在您的 `settings.yaml` 文件中配置）。
管道完成后，您应该看到一个名为 `./ragtest/output` 的新文件夹，其中包含一系列parquet文件。

# 使用查询引擎

现在让我们使用这个数据集提出一些问题。

以下是使用全局搜索询问高级问题的示例：

```sh
graphrag query \
--root ./ragtest \
--method global \
--query "这个故事的主要主题是什么？"
```

以下是使用本地搜索询问有关特定角色的更具体问题的示例：

```sh
graphrag query \
--root ./ragtest \
--method local \
--query "斯克鲁奇是谁，他的主要关系是什么？"
```

请参阅[查询引擎](query/overview.md)文档，了解如何在索引器完成执行后利用我们的本地和全局搜索机制从数据中提取有意义见解的详细信息。

# 深入了解

- 有关配置GraphRAG的更多详细信息，请参阅[配置文档](config/overview.md)。
- 要了解有关初始化的更多信息，请参阅[初始化文档](config/init.md)。
- 有关使用CLI的更多详细信息，请参阅[CLI文档](cli.md)。
- 查看我们的[可视化指南](visualization_guide.md)，获得更交互式的调试和探索知识图谱体验。
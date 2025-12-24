# 招标书智能分析系统

基于 GraphRAG 的招标书自动解读方案,帮助您准确、完整地提取招标书中的关键信息。

## 📁 文件清单

### 核心文档
- **`QUICK_START.md`** - 快速开始指南,3步上手
- **`tender_analysis_guide.md`** - 详细的方法论和最佳实践指南
- **`README_招标书分析.md`** - 本文件,总览说明

### 配置文件
- **`tender_settings.yaml`** - 招标书专用GraphRAG配置
  - 定制化的实体类型(投标资质、评分项、技术参数等)
  - 优化的分块参数,避免信息跨块丢失
  - 启用Claims提取,捕获具体要求

### 提示词模板
- **`prompts/extract_tender_claims.txt`** - 招标书Claims提取专用提示词
  - 针对资质标准、评分规则、参数指标等的精确提取
  - 包含详细的提取规则和示例

### 自动化脚本
- **`tender_analysis.sh`** - 一键分析脚本
  - 自动初始化GraphRAG项目
  - 自动配置招标书专用设置
  - 自动构建知识图谱索引
  
- **`tender_query_suite.py`** - 标准查询套件
  - 预定义的系统化查询流程
  - 自动生成Excel格式报告
  - 输出JSON格式结果供程序化处理

- **`example_queries.py`** - 查询示例脚本
  - 6种预定义查询模板
  - 可单独或批量执行
  - 可生成批处理脚本

## 🚀 快速开始

### 最简单的方式(推荐)

```bash
# 1. 准备招标书文本文件(UTF-8编码)
# 将PDF转为txt格式

# 2. 配置API密钥
export GRAPHRAG_API_KEY="your-openai-api-key"

# 3. 一键执行分析
cd /workspace
./tender_analysis.sh /path/to/tender_document.txt

# 4. 等待索引构建完成后,运行查询套件
python tender_query_suite.py \
  --root ./tender_analysis_YYYYMMDD_HHMMSS \
  --output report.xlsx
```

### 手动方式(更灵活)

参见 `QUICK_START.md` 中的详细步骤。

## 📋 核心功能

### 1. 投标资质提取
- ✅ 企业资质类别和等级
- ✅ 人员资质要求
- ✅ 业绩要求
- ✅ 财务要求
- ✅ 证明文件清单
- ✅ 必选/可选标注
- ✅ 不满足后果说明

### 2. 评分标准提取
- ✅ 评分维度和权重
- ✅ 评分项和分值
- ✅ 评分细则和计算方法
- ✅ 加分项和减分项
- ✅ 特殊评分规则
- ✅ 分值总和验证

### 3. 技术参数提取
- ✅ 技术参数清单
- ✅ 性能指标要求
- ✅ 技术标准(GB/T等)
- ✅ 必选/可选区分
- ✅ 验收标准
- ✅ 不满足后果

### 4. 商务条款提取
- ✅ 价格和金额要求
- ✅ 付款条件和比例
- ✅ 交付时间和周期
- ✅ 质保和服务要求
- ✅ 关键时间节点

### 5. 风险识别
- ✅ 一票否决条款
- ✅ 资格审查要点
- ✅ 重要时间节点
- ✅ 关键金额要求

## 🎯 核心优势

### 相比传统人工阅读的优势

| 传统方式 | GraphRAG方案 |
|---------|-------------|
| ❌ 容易遗漏关键信息 | ✅ 系统化提取,多轮验证 |
| ❌ 人工理解有偏差 | ✅ 基于原文,准确引用 |
| ❌ 难以建立关联关系 | ✅ 知识图谱自动建立关系 |
| ❌ 效率低,耗时长 | ✅ 自动化处理,快速完成 |
| ❌ 难以交叉验证 | ✅ 多角度查询,交叉核对 |
| ❌ 结果不便结构化 | ✅ 直接生成结构化报告 |

### 关键技术特性

1. **知识图谱**:自动构建实体和关系网络,确保信息关联完整
2. **多轮提取**:通过max_gleanings参数,多次提取减少遗漏
3. **Claims提取**:专门捕获具体要求和数值标准
4. **分块优化**:增大chunk size和overlap,保持条款完整性
5. **多种查询方式**:Local/Global/Drift/Basic Search结合使用
6. **交叉验证**:多角度查询,相互验证,提高准确度

## 📊 输出成果

### 标准输出

1. **Excel报告** (`report.xlsx`)
   - 投标资质清单表
   - 评分标准明细表
   - 技术要求对照表
   - 商务条款汇总表
   - 关键事项提示表

2. **JSON数据** (`results.json`)
   - 结构化数据,便于程序处理
   - 包含完整的查询记录和结果

3. **知识图谱** (`.graphml文件`)
   - 可视化图谱文件
   - 可用Gephi、yEd等工具打开

4. **原始数据** (`output/目录`)
   - 实体表(entities)
   - 关系表(relationships)
   - 社区报告(communities)
   - Claims表(claims)

## ✅ 质量保证

### 三重验证机制

1. **多轮提取验证**
   ```yaml
   max_gleanings: 2  # 多次提取,减少遗漏
   ```

2. **多角度查询验证**
   - 按章节查询
   - 按关键词查询
   - 按实体类型查询
   - 全局概览查询

3. **人工复核验证**
   - 关键信息务必人工确认
   - 特别注意附件和表格
   - 核对分值总和
   - 检查逻辑一致性

### 完整性检查清单

在输出最终报告前,务必检查:

- [ ] 已执行至少3种不同角度的查询
- [ ] 已执行完整性验证查询
- [ ] 评分项总分与招标书一致
- [ ] 所有资质都有明确标准
- [ ] 已标注原文出处
- [ ] 已人工复核附件、表格内容
- [ ] 已区分必选项和可选项
- [ ] 已标注否决条款
- [ ] 输出格式结构化
- [ ] 已生成质量验证报告

## 🔧 使用示例

### 示例1: 查看所有可用的查询模板

```bash
python example_queries.py --list
```

### 示例2: 查看具体查询的内容

```bash
python example_queries.py --show qualifications
```

### 示例3: 执行单个查询

```bash
python example_queries.py --query qualifications --root ./my_tender_project
```

### 示例4: 执行所有查询

```bash
python example_queries.py --query all --root ./my_tender_project
```

### 示例5: 生成批处理脚本

```bash
python example_queries.py --generate-commands --root ./my_tender_project
# 生成 run_all_queries.sh
./run_all_queries.sh
```

### 示例6: 自定义查询

```bash
cd ./my_tender_project

python -m graphrag query \
  --root . \
  --method local \
  "列出所有必须满足的资质要求,标注等级和证明文件"
```

## ⚠️ 重要提示

### 使用前必读

1. **成本控制**
   - GraphRAG索引构建会调用大量LLM API
   - 建议先用小文档测试
   - 监控API使用量和费用

2. **时间预期**
   - 小文档(< 10页): 5-10分钟
   - 中等文档(10-50页): 15-30分钟
   - 大文档(> 50页): 30分钟以上

3. **准确性说明**
   - GraphRAG大幅降低遗漏风险,但不能100%保证
   - 关键项目务必人工复核
   - 建议输出结果标注置信度

4. **文件格式**
   - 最佳格式: UTF-8编码的纯文本
   - PDF需要先转换,注意表格转换质量
   - Word文档建议另存为txt格式

5. **隐私安全**
   - 敏感招标书注意数据安全
   - 考虑使用本地部署的LLM
   - 或使用支持私有部署的Azure OpenAI

## 📚 详细文档

### 新手入门
1. 先阅读 `QUICK_START.md`
2. 按步骤执行第一次分析
3. 查看生成的报告

### 深入学习
1. 阅读 `tender_analysis_guide.md`
2. 了解最佳实践和高级技巧
3. 学习质量保证方法

### 问题排查
1. 查看 `QUICK_START.md` 的故障排除章节
2. 检查 `reports/` 目录下的日志文件
3. 参考GraphRAG官方文档

## 🔗 相关资源

- **GraphRAG官方文档**: https://microsoft.github.io/graphrag
- **GraphRAG GitHub**: https://github.com/microsoft/graphrag
- **GraphRAG论文**: https://arxiv.org/pdf/2404.16130
- **Prompt Tuning指南**: https://microsoft.github.io/graphrag/prompt_tuning/

## 💡 最佳实践建议

### 分析前
1. ✅ 确保招标书文本格式正确(UTF-8)
2. ✅ 特别注意表格的格式转换
3. ✅ 检查附件是否都已包含
4. ✅ 配置足够的API quota

### 分析中
1. ✅ 监控索引构建进度
2. ✅ 出现错误及时查看日志
3. ✅ 记录可能的问题点

### 分析后
1. ✅ 使用多种查询方式验证
2. ✅ 核对关键数值(分值总和等)
3. ✅ 人工复核重要信息
4. ✅ 保存分析结果和原始数据

## 🎓 典型工作流程

```
1. 准备阶段
   ├─ 获取招标书PDF
   ├─ 转换为UTF-8文本
   └─ 检查转换质量(特别是表格)

2. 配置阶段
   ├─ 配置API密钥
   ├─ 复制招标书专用配置
   └─ 根据需要调整配置参数

3. 索引构建阶段
   ├─ 运行tender_analysis.sh
   ├─ 等待构建完成(5-30分钟)
   └─ 检查是否有错误

4. 查询分析阶段
   ├─ 执行预定义查询套件
   ├─ 针对性地执行自定义查询
   ├─ 使用不同方法交叉验证
   └─ 执行完整性验证查询

5. 结果整理阶段
   ├─ 生成Excel报告
   ├─ 导出JSON数据
   ├─ 人工复核关键信息
   └─ 标注需要确认的项目

6. 质量审查阶段
   ├─ 核对分值总和
   ├─ 检查必选项完整性
   ├─ 验证技术参数准确性
   ├─ 确认否决条款
   └─ 最终人工审阅

7. 输出交付阶段
   ├─ 生成最终报告
   ├─ 标注数据来源和置信度
   ├─ 附加审查意见
   └─ 归档原始数据
```

## 📞 技术支持

### 常见问题
参见 `QUICK_START.md` 的故障排除章节

### 获取帮助
1. 查看项目文档: `tender_analysis_guide.md`
2. GraphRAG官方文档: https://microsoft.github.io/graphrag
3. GitHub Issues: https://github.com/microsoft/graphrag/issues

## 📝 更新日志

### 2024-12-24
- ✅ 创建完整的招标书分析解决方案
- ✅ 提供一键分析脚本
- ✅ 提供标准查询套件
- ✅ 提供查询示例和模板
- ✅ 提供详细的方法论指南
- ✅ 提供配置文件和提示词模板

## 📄 许可说明

本分析方案基于 Microsoft GraphRAG 项目构建。
GraphRAG 采用 MIT License。

---

## 开始使用

```bash
# 克隆或进入项目目录
cd /workspace

# 查看快速开始指南
cat QUICK_START.md

# 或直接运行分析(确保已配置API密钥)
./tender_analysis.sh /path/to/your/tender_document.txt
```

**祝您分析顺利,投标成功! 🎯**

---

*最后更新: 2024-12-24*

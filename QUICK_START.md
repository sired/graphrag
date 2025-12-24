# 招标书分析 - 快速开始

## 🚀 三步快速上手

### 第一步: 准备招标书文件
```bash
# 将招标书转换为UTF-8编码的文本文件
# 推荐工具: pdftotext, Adobe Acrobat, 或在线PDF转换器
# 保存为: tender_document.txt
```

### 第二步: 配置API密钥
```bash
# 方式1: 设置环境变量
export GRAPHRAG_API_KEY="your-api-key"

# 方式2: 创建.env文件(脚本会自动使用)
echo "GRAPHRAG_API_KEY=your-api-key" > .env
```

### 第三步: 运行分析脚本
```bash
cd /workspace
./tender_analysis.sh /path/to/tender_document.txt
```

## 📋 完整工作流程

### 方案A: 使用一键脚本(推荐)

```bash
# 1. 执行分析脚本
./tender_analysis.sh 招标书.txt

# 2. 等待索引构建完成(5-30分钟)

# 3. 运行查询套件
python tender_query_suite.py \
  --root ./tender_analysis_YYYYMMDD_HHMMSS \
  --output report.xlsx
```

### 方案B: 手动步骤(更灵活)

```bash
# 1. 初始化项目
cd /workspace
python -m graphrag init --root ./my_tender_project

# 2. 复制配置
cp tender_settings.yaml ./my_tender_project/settings.yaml
cp -r prompts ./my_tender_project/

# 3. 放置招标书文件
cp 招标书.txt ./my_tender_project/input/

# 4. 配置API密钥
echo "GRAPHRAG_API_KEY=your-key" > ./my_tender_project/.env

# 5. 构建索引
python -m graphrag index --root ./my_tender_project

# 6. 开始查询
cd ./my_tender_project

# 查询资质要求
python -m graphrag query --root . --method local \
  "列出所有投标资质要求,包括等级、证书、证明文件"

# 查询评分标准
python -m graphrag query --root . --method global \
  "总结评分标准的完整体系,包括所有维度、评分项和分值"

# 查询技术参数
python -m graphrag query --root . --method local \
  "列出所有技术参数要求,区分必选项和可选项"
```

## 🔍 常用查询示例

### 投标资质查询
```bash
python -m graphrag query --root . --method local \
  "详细列出所有投标资质要求:
   1. 资质名称和级别
   2. 证明文件
   3. 必选/可选
   4. 不满足的后果"
```

### 评分标准查询
```bash
python -m graphrag query --root . --method global \
  "以树状结构展示评分标准:
   - 主要评分维度
   - 每个维度下的评分项
   - 各评分项的分值和评分细则"
```

### 技术参数查询
```bash
python -m graphrag query --root . --method local \
  "列出所有技术参数和性能指标:
   - 参数名称
   - 技术标准
   - 必选/建议
   - 验收方法"
```

### 商务条款查询
```bash
python -m graphrag query --root . --method local \
  "总结所有商务条款:
   - 价格和金额要求
   - 付款条件
   - 交付时间
   - 质保服务"
```

### 否决条款查询
```bash
python -m graphrag query --root . --method local \
  "列出所有可能导致投标被否决的条款和条件"
```

### 交叉验证查询
```bash
# 第1轮: 提取主要类别
python -m graphrag query --root . --method global \
  "招标书包含哪些主要类别的要求?"

# 第2轮: 针对每个类别深入查询
python -m graphrag query --root . --method local \
  "关于{具体类别},有哪些详细要求?"

# 第3轮: 验证完整性
python -m graphrag query --root . --method local \
  "是否还有其他要求在前面的查询中未被提及?"
```

## 📊 结果输出格式

### 方式1: 命令行输出
查询结果直接显示在终端,适合快速查看

### 方式2: Excel报告(使用查询套件)
```bash
python tender_query_suite.py --root . --output report.xlsx
```
生成包含以下工作表的Excel文件:
- 投标资质
- 评分标准  
- 技术要求
- 商务条款
- 关键事项
- 查询记录

### 方式3: JSON格式(程序化处理)
```bash
python tender_query_suite.py --root . --json results.json
```

### 方式4: 图谱可视化
```bash
# 导出GraphML文件(需在settings.yaml中启用)
# 文件位置: output/*/artifacts/*.graphml
# 使用Gephi、yEd等工具打开
```

## ✅ 质量检查清单

完成查询后,务必检查:

**投标资质**
- [ ] 所有资质类别已识别
- [ ] 级别/等级要求明确
- [ ] 证明文件清单完整
- [ ] 必选/可选状态已标注

**评分标准**
- [ ] 评分维度完整
- [ ] 所有评分项已列出
- [ ] 分值总和正确
- [ ] 评分细则清晰

**技术要求**
- [ ] 技术参数清单完整
- [ ] 必选/可选已区分
- [ ] 技术标准已列出
- [ ] 验收标准明确

**商务条款**
- [ ] 金额要求完整
- [ ] 付款条件清晰
- [ ] 时间节点明确
- [ ] 质保服务要求完整

**关键事项**
- [ ] 否决条款已全部识别
- [ ] 重要时间节点已标注
- [ ] 特殊要求已提取

## ⚠️ 注意事项

1. **首次使用建议用小文档测试流程**
2. **索引构建可能需要5-30分钟,取决于文档大小**
3. **建议使用GPT-4模型以获得更好的提取准确度**
4. **关键信息务必人工复核,确保准确性**
5. **原始招标书PDF建议先转为文本格式**
6. **表格数据需要特别注意格式转换**
7. **附件和附表内容不要遗漏**

## 🔧 故障排除

### 问题1: 索引构建失败
```bash
# 检查API密钥
cat .env

# 检查输入文件编码
file -i input/tender_document.txt
# 应显示: charset=utf-8

# 查看详细错误日志
python -m graphrag index --root . --verbose
```

### 问题2: 查询结果不完整
```bash
# 方案1: 增加提取轮次
# 编辑settings.yaml:
# max_gleanings: 3  (从2改为3)

# 方案2: 使用多轮查询
# 先用global search获取全局视图
# 再用local search深入查询细节

# 方案3: 启用claims提取
# 编辑settings.yaml:
# extract_claims:
#   enabled: true
```

### 问题3: 查询速度慢
```bash
# 使用basic_search(更快,但可能不够全面)
python -m graphrag query --root . --method basic "your query"

# 或调整并发请求数
# 编辑settings.yaml:
# concurrent_requests: 10  (提高并发)
```

### 问题4: 中文显示问题
```bash
# 确保所有文件使用UTF-8编码
# 检查终端编码设置
echo $LANG
# 应包含UTF-8,如: zh_CN.UTF-8
```

## 📚 更多资源

- **详细指南**: `tender_analysis_guide.md`
- **配置说明**: `tender_settings.yaml`
- **官方文档**: https://microsoft.github.io/graphrag
- **GraphRAG论文**: https://arxiv.org/pdf/2404.16130

## 💡 最佳实践

1. **分阶段查询**: 先全局概览,再局部深入
2. **交叉验证**: 用不同角度的查询验证结果
3. **保留原文**: 查询时要求引用原文出处
4. **结构化输出**: 使用清单、表格等结构化格式
5. **人工复核**: 关键信息必须人工确认
6. **版本管理**: 保存不同版本的查询结果
7. **文档归档**: 保留原始文件和分析报告

## 📞 获取帮助

如遇问题,请查看:
1. 错误日志: `reports/`目录下的日志文件
2. 详细指南: `tender_analysis_guide.md`
3. GraphRAG文档: https://microsoft.github.io/graphrag/
4. 项目Issues: https://github.com/microsoft/graphrag/issues

---

**祝您分析顺利! 🎯**

# 招标书分析速查表

## ⚡ 快速命令

### 一键分析
```bash
./tender_analysis.sh 招标书.txt
```

### 执行查询套件
```bash
python tender_query_suite.py --root ./项目目录 --output report.xlsx
```

### 查看可用查询
```bash
python example_queries.py --list
```

### 执行单个查询
```bash
cd 项目目录
python -m graphrag query --root . --method local "你的查询"
```

---

## 📋 预定义查询

| 查询Key | 说明 | 命令 |
|---------|------|------|
| `qualifications` | 投标资质完整清单 | `example_queries.py --query qualifications` |
| `scoring_system` | 评分标准体系 | `example_queries.py --query scoring_system` |
| `technical_params` | 技术参数要求 | `example_queries.py --query technical_params` |
| `commercial_terms` | 商务条款汇总 | `example_queries.py --query commercial_terms` |
| `rejection_clauses` | 否决条款清单 | `example_queries.py --query rejection_clauses` |
| `verification` | 完整性验证 | `example_queries.py --query verification` |
| `summary` | 核心要点摘要 | `example_queries.py --query summary` |

---

## 🔧 常用配置

### API密钥设置
```bash
# 方式1: 环境变量
export GRAPHRAG_API_KEY="sk-..."

# 方式2: .env文件
echo "GRAPHRAG_API_KEY=sk-..." > .env
```

### 查询方法选择

| 方法 | 适用场景 | 特点 |
|------|---------|------|
| `local` | 精确查询具体信息 | 基于实体关系,准确度高 |
| `global` | 获取全局概览 | 整体视图,适合总结 |
| `drift` | 探索式查询 | 发现新关联 |
| `basic` | 快速查询 | 速度快,适合简单问题 |

---

## ✅ 必查清单

### 投标资质
- [ ] 企业资质类别和等级
- [ ] 人员资质要求
- [ ] 业绩要求
- [ ] 财务要求
- [ ] 证明文件清单

### 评分标准
- [ ] 所有评分维度
- [ ] 所有评分项和分值
- [ ] 评分细则
- [ ] 分值总和 = 总分?
- [ ] 特殊规则(加分/减分)

### 技术要求
- [ ] 技术参数清单
- [ ] 必选/可选区分
- [ ] 技术标准
- [ ] 验收标准

### 商务条款
- [ ] 价格金额要求
- [ ] 付款条件
- [ ] 交付时间
- [ ] 质保服务

### 风险项
- [ ] 一票否决条款
- [ ] 关键时间节点
- [ ] 重要金额要求

---

## 🎯 质量检查

### 完整性验证
```bash
python -m graphrag query --root . --method local \
  "检查是否还有遗漏的要求,特别注意附件、表格、备注"
```

### 分值验证
```bash
python -m graphraf query --root . --method local \
  "计算所有评分项的总分,验证是否等于招标书声明的总分"
```

### 交叉验证
```bash
# 第1轮
python -m graphrag query --root . --method global "总体概览"
# 第2轮
python -m graphrag query --root . --method local "详细信息"
# 第3轮
python -m graphrag query --root . --method local "是否有遗漏?"
```

---

## 📁 重要文件路径

```
项目目录/
├── input/              # 输入文件
├── output/             # 输出结果
│   └── 时间戳/
│       ├── artifacts/  # 实体、关系、社区等
│       └── *.graphml   # 图谱文件(如启用)
├── cache/              # 缓存
├── reports/            # 日志报告
├── prompts/            # 提示词
├── settings.yaml       # 配置文件
└── .env               # API密钥
```

---

## 🐛 故障排除

### 索引失败
```bash
# 检查API密钥
cat .env

# 检查文件编码
file -i input/*.txt

# 查看详细日志
python -m graphrag index --root . --verbose
```

### 查询无结果
```bash
# 检查索引是否完成
ls output/

# 尝试不同查询方法
--method local   # 改为 --method global

# 简化查询内容
```

### 中文乱码
```bash
# 检查系统编码
echo $LANG

# 确保文件是UTF-8
iconv -f GBK -t UTF-8 input.txt > input_utf8.txt
```

---

## 💾 备份与导出

### 导出结果
```bash
# 导出Excel
python tender_query_suite.py --root . --output report.xlsx

# 导出JSON
python tender_query_suite.py --root . --json results.json

# 导出图谱(需在settings.yaml中启用)
# 文件自动保存在 output/*/artifacts/*.graphml
```

### 备份项目
```bash
# 打包整个项目
tar -czf tender_backup_$(date +%Y%m%d).tar.gz 项目目录/

# 仅备份结果
cp -r 项目目录/output ./backup_output
```

---

## 📞 快速帮助

| 问题 | 解决方案 |
|------|---------|
| 不知从何开始 | `cat QUICK_START.md` |
| 需要详细指导 | `cat tender_analysis_guide.md` |
| 查看所有查询 | `python example_queries.py --list` |
| 索引构建失败 | 查看 `reports/` 目录日志 |
| 查询结果不准 | 尝试不同查询方法,多轮验证 |
| 成本太高 | 减小文档,降低并发请求数 |

---

## ⏱️ 时间预估

| 任务 | 小文档 | 中文档 | 大文档 |
|------|-------|-------|-------|
| 索引构建 | 5-10分钟 | 15-30分钟 | 30-60分钟 |
| 单个查询 | 10-30秒 | 30-60秒 | 1-2分钟 |
| 完整套件 | 5-10分钟 | 10-20分钟 | 20-40分钟 |

*文档大小: 小(<10页), 中(10-50页), 大(>50页)*

---

## 🎓 最佳实践

1. ✅ **先小后大**: 先用小文档测试流程
2. ✅ **多轮验证**: 使用不同查询方法交叉验证
3. ✅ **保留原文**: 查询时要求引用原文出处
4. ✅ **人工复核**: 关键信息必须人工确认
5. ✅ **结构化输出**: 使用表格、清单等格式
6. ✅ **版本管理**: 保存不同版本的分析结果

---

**提示**: 收藏本页面以便快速查阅! 📌

*最后更新: 2024-12-24*

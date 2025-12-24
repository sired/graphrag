#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
招标书查询示例脚本
演示如何使用GraphRAG进行各类查询
"""

import argparse
from pathlib import Path


# 预定义的查询模板
QUERY_TEMPLATES = {
    "qualifications": {
        "name": "投标资质完整清单",
        "method": "local",
        "query": """
请详细列出招标书中的所有投标资质要求,按以下格式输出:

### 企业资质
- 资质名称: [完整名称]
- 级别要求: [具体等级]
- 证明文件: [需要提供的文件]
- 必选/可选: [必须/建议/可选]
- 不满足后果: [否决投标/不得分/减分]
- 原文出处: [章节或页码]

### 人员资质
[同上格式]

### 业绩要求
[同上格式]

### 财务要求
[同上格式]

请确保覆盖所有资质类别,不要遗漏。
"""
    },
    
    "scoring_system": {
        "name": "评分标准体系",
        "method": "global",
        "query": """
请构建完整的评分标准体系,使用树状结构展示:

## 评分标准总体框架 (总分: XX分)

### 一级维度1: [名称] (XX分)
  #### 二级评分项1.1: [名称] (XX分)
    - 评分标准: [详细说明]
    - 计算方法: [如何计分]
    - 证明材料: [需要提供的]
  
  #### 二级评分项1.2: [名称] (XX分)
    - 评分标准: [详细说明]
    - 计算方法: [如何计分]
    - 证明材料: [需要提供的]

### 一级维度2: [名称] (XX分)
  [同上格式]

### 特殊规则
- 加分项: [说明]
- 一票否决项: [说明]
- 其他特殊规则: [说明]

请确保:
1. 所有评分项的分值总和等于总分
2. 包含所有评分维度和子项
3. 评分细则详细清晰
"""
    },
    
    "technical_params": {
        "name": "技术参数要求",
        "method": "local",
        "query": """
请列出所有技术参数和性能指标要求:

| 序号 | 参数名称 | 技术要求/标准 | 必选/可选 | 验收标准 | 不满足后果 | 原文出处 |
|------|----------|--------------|-----------|----------|-----------|----------|
| 1    |          |              |           |          |           |          |

同时列出需要遵循的技术标准:
- 国家标准(GB/T): 
- 行业标准:
- 国际标准:
- 其他标准:

请确保:
1. 区分必选参数和可选参数
2. 包含所有技术指标的具体数值或范围
3. 标注不满足各参数的后果
"""
    },
    
    "commercial_terms": {
        "name": "商务条款汇总",
        "method": "local",
        "query": """
请总结所有商务条款:

### 价格和金额
- 投标报价要求: 
- 投标保证金: [金额/缴纳方式/退还条件]
- 履约保证金: [金额/缴纳方式/退还条件]
- 其他费用: 

### 付款条件
- 付款方式: 
- 付款比例: 
  * 首付: XX%,条件:
  * 进度款: XX%,条件:
  * 尾款: XX%,条件:

### 时间要求
- 交付期限: 
- 实施周期: 
- 关键时间节点:
  * [日期]: [事项]
  * [日期]: [事项]

### 质保和服务
- 质保期: 
- 质保内容: 
- 售后服务要求: 
- 培训要求: 

请确保包含所有金额、时间、条件等关键信息。
"""
    },
    
    "rejection_clauses": {
        "name": "否决条款清单",
        "method": "local",
        "query": """
请列出所有可能导致投标被否决的条款:

### 资格性否决
1. [条款内容]
   - 触发条件: 
   - 原文出处:

### 符合性否决
[同上格式]

### 其他否决情形
[同上格式]

### 重要时间节点(逾期后果)
- [时间]: [事项] - 后果: [否决/无效]

请特别标注:
- ⚠️ 一票否决项
- ⏰ 时间要求严格的项目
- 📄 文件缺失会导致否决的项目
"""
    },
    
    "verification": {
        "name": "完整性验证",
        "method": "local",
        "query": """
请执行完整性检查:

### 1. 资质要求检查
已提取的资质类别: [列出]
可能遗漏的资质: [检查附件、表格、备注]

### 2. 评分标准检查  
已提取的评分项总分: [计算]
招标书声明的总分: [查找]
是否一致: [是/否,如否说明差异]

### 3. 技术参数检查
已提取的参数数量: [统计]
是否涵盖所有表格: [是/否]
是否涵盖附件内容: [是/否]

### 4. 易遗漏内容检查
- 附件中的要求: [有/无]
- 附表中的数据: [有/无]
- 括号中的说明: [有/无]
- 脚注备注: [有/无]
- 参照引用: [有/无]

### 5. 建议
基于当前提取情况,建议重点关注: [说明]
"""
    },
    
    "summary": {
        "name": "招标书核心要点",
        "method": "global",
        "query": """
请提供招标书的核心要点摘要:

## 一、项目基本信息
- 项目名称: 
- 招标人: 
- 预算金额: 
- 关键时间:

## 二、资质门槛(必须满足)
1. [最关键的资质要求]
2. [次要的资质要求]
...

## 三、评分标准框架
- 技术评分: XX分 (占XX%)
- 商务评分: XX分 (占XX%)
- 价格评分: XX分 (占XX%)
- 其他: XX分 (占XX%)

## 四、核心技术要求
1. [最关键的技术指标]
2. [重要的性能要求]
...

## 五、商务关键点
- 投标保证金: 
- 交付期: 
- 付款方式: 
- 质保期: 

## 六、风险提示
⚠️ 一票否决项:
1. [列出]
...

⏰ 关键时间节点:
- [日期]: [截止事项]
...

💰 重要金额要求:
- [金额要求]
...

这是一份高层次的概览,便于快速把握招标书要点。
"""
    }
}


def print_query_info(query_key: str, query_info: dict):
    """打印查询信息"""
    print("\n" + "="*60)
    print(f"查询: {query_info['name']}")
    print(f"方法: {query_info['method']}")
    print("="*60)
    print("\n查询内容:")
    print(query_info['query'])
    print("\n" + "="*60)


def generate_command(root_dir: str, query_key: str, query_info: dict) -> str:
    """生成GraphRAG查询命令"""
    query_text = query_info['query'].strip().replace('\n', ' ').replace('"', '\\"')
    
    command = f"""python -m graphrag query \\
  --root "{root_dir}" \\
  --method {query_info['method']} \\
  "{query_text}"
"""
    return command


def main():
    parser = argparse.ArgumentParser(
        description="招标书查询示例 - 提供预定义的查询模板"
    )
    parser.add_argument(
        "--root",
        type=str,
        default=".",
        help="GraphRAG项目根目录 (默认: 当前目录)"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="列出所有可用的查询模板"
    )
    parser.add_argument(
        "--query",
        type=str,
        choices=list(QUERY_TEMPLATES.keys()) + ["all"],
        help="执行指定的查询 (或 'all' 执行所有查询)"
    )
    parser.add_argument(
        "--show",
        type=str,
        choices=list(QUERY_TEMPLATES.keys()),
        help="显示指定查询的详细内容"
    )
    parser.add_argument(
        "--generate-commands",
        action="store_true",
        help="生成所有查询命令到shell脚本"
    )
    
    args = parser.parse_args()
    
    # 列出所有查询模板
    if args.list:
        print("\n可用的查询模板:")
        print("-" * 60)
        for key, info in QUERY_TEMPLATES.items():
            print(f"  {key:20s} - {info['name']}")
        print("-" * 60)
        print(f"\n总共 {len(QUERY_TEMPLATES)} 个查询模板")
        print("\n使用方法:")
        print(f"  python {Path(__file__).name} --show <query_key>  # 查看查询内容")
        print(f"  python {Path(__file__).name} --query <query_key> --root <path>  # 执行查询")
        return
    
    # 显示查询内容
    if args.show:
        query_info = QUERY_TEMPLATES[args.show]
        print_query_info(args.show, query_info)
        print("\n执行此查询的命令:")
        print(generate_command(args.root, args.show, query_info))
        return
    
    # 生成命令脚本
    if args.generate_commands:
        output_file = "run_all_queries.sh"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("#!/bin/bash\n")
            f.write("# 招标书查询脚本 - 自动生成\n")
            f.write(f"# 生成时间: {__import__('datetime').datetime.now()}\n\n")
            f.write(f'PROJECT_ROOT="{args.root}"\n')
            f.write('OUTPUT_DIR="query_results"\n')
            f.write('mkdir -p "$OUTPUT_DIR"\n\n')
            
            for key, info in QUERY_TEMPLATES.items():
                f.write(f"# {info['name']}\n")
                f.write(f"echo '正在执行: {info['name']}...'\n")
                cmd = generate_command("$PROJECT_ROOT", key, info)
                f.write(cmd)
                f.write(f' > "$OUTPUT_DIR/{key}.txt" 2>&1\n')
                f.write(f"echo '✓ 完成: {info['name']}'\n\n")
            
            f.write('echo "所有查询已完成!"\n')
            f.write('echo "结果保存在: $OUTPUT_DIR/"\n')
        
        # 添加执行权限
        import os
        os.chmod(output_file, 0o755)
        
        print(f"✓ 已生成查询脚本: {output_file}")
        print(f"\n执行方法:")
        print(f"  ./{output_file}")
        return
    
    # 执行查询
    if args.query:
        if args.query == "all":
            queries_to_run = list(QUERY_TEMPLATES.keys())
        else:
            queries_to_run = [args.query]
        
        print(f"\n准备执行 {len(queries_to_run)} 个查询...")
        print(f"项目目录: {args.root}")
        
        import subprocess
        
        for query_key in queries_to_run:
            query_info = QUERY_TEMPLATES[query_key]
            print(f"\n{'='*60}")
            print(f"[{queries_to_run.index(query_key)+1}/{len(queries_to_run)}] {query_info['name']}")
            print(f"{'='*60}")
            
            # 构建命令
            cmd = [
                "python", "-m", "graphrag", "query",
                "--root", args.root,
                "--method", query_info['method'],
                query_info['query']
            ]
            
            # 执行命令
            try:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    encoding='utf-8'
                )
                
                if result.returncode == 0:
                    print("\n查询结果:")
                    print("-" * 60)
                    print(result.stdout)
                    print("-" * 60)
                else:
                    print(f"\n✗ 查询失败:")
                    print(result.stderr)
            
            except Exception as e:
                print(f"\n✗ 执行出错: {e}")
        
        return
    
    # 如果没有指定任何操作,显示帮助
    parser.print_help()


if __name__ == "__main__":
    main()

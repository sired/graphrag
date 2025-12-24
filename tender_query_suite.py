#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
招标书标准查询套件
自动执行一系列查询以提取完整的招标信息
"""

import os
import sys
import json
import argparse
from pathlib import Path
from typing import List, Dict, Any
import pandas as pd
from datetime import datetime


class TenderQuerySuite:
    """招标书查询套件"""
    
    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)
        self.results = {
            "qualifications": [],
            "scoring_standards": [],
            "technical_requirements": [],
            "commercial_terms": [],
            "critical_items": [],
            "metadata": {}
        }
    
    def load_search_engine(self):
        """加载搜索引擎"""
        # 这里需要根据实际的GraphRAG API来实现
        # 示例代码框架
        try:
            # TODO: 实际实现中需要导入graphrag的查询模块
            # from graphrag.query import LocalSearch, GlobalSearch
            print("正在加载GraphRAG搜索引擎...")
            # self.local_search = LocalSearch(...)
            # self.global_search = GlobalSearch(...)
            return True
        except Exception as e:
            print(f"加载搜索引擎失败: {e}")
            return False
    
    def query_qualifications(self) -> List[Dict]:
        """查询投标资质要求"""
        print("\n[1/5] 正在提取投标资质要求...")
        
        queries = [
            {
                "name": "资质概览",
                "query": """
                列出招标书中所有投标资质要求,包括:
                1. 企业资质类别和等级
                2. 人员资质要求
                3. 业绩要求
                4. 财务要求
                5. 其他资质要求
                请逐项列出,不要遗漏
                """
            },
            {
                "name": "资质详细要求",
                "query": """
                对于每一项资质要求,详细说明:
                1. 资质的完整名称
                2. 需要达到的等级或标准
                3. 需要提供的证明文件
                4. 是否为必须项
                5. 不满足的后果
                请引用原文准确表述
                """
            },
            {
                "name": "资质验证",
                "query": """
                检查是否还有其他资质要求在前面的查询中未被覆盖,
                特别注意:
                - 附件中的资质要求
                - 表格中的资质条款
                - 备注说明中的资质要求
                - 间接引用的资质标准
                """
            }
        ]
        
        results = []
        for q in queries:
            print(f"  - {q['name']}")
            # TODO: 实际调用search
            # result = self.local_search.search(q['query'])
            # results.append({"query": q['name'], "result": result})
        
        return results
    
    def query_scoring_standards(self) -> List[Dict]:
        """查询评分标准"""
        print("\n[2/5] 正在提取评分标准...")
        
        queries = [
            {
                "name": "评分框架",
                "query": """
                说明评分标准的总体框架:
                1. 主要评分维度(如技术分、商务分、价格分等)
                2. 每个维度的满分值或权重比例
                3. 总分构成
                请以结构化方式展示
                """
            },
            {
                "name": "评分项明细",
                "query": """
                对于每个评分维度,列出其下的所有评分项:
                1. 评分项名称
                2. 该评分项的分值
                3. 评分项之间的关系(并列/层级)
                请确保覆盖所有评分项
                """
            },
            {
                "name": "评分细则",
                "query": """
                对于每个评分项,说明具体的评分规则:
                1. 如何判定得分高低
                2. 评分的计算方法或公式
                3. 得分的判断标准
                4. 需要提供的证明材料
                请包含所有评分细节
                """
            },
            {
                "name": "特殊评分规则",
                "query": """
                说明是否存在以下特殊评分规则:
                1. 加分项
                2. 减分或扣分项
                3. 一票否决项
                4. 评分项之间的互斥或联动关系
                5. 评分上限或下限
                """
            },
            {
                "name": "评分总和验证",
                "query": """
                计算所有评分项的分值总和,验证是否与招标书声明的总分一致。
                如有差异,说明可能的原因。
                """
            }
        ]
        
        results = []
        for q in queries:
            print(f"  - {q['name']}")
            # TODO: 实际调用search
            results.append({"query": q['name'], "result": None})
        
        return results
    
    def query_technical_requirements(self) -> List[Dict]:
        """查询技术参数要求"""
        print("\n[3/5] 正在提取技术参数要求...")
        
        queries = [
            {
                "name": "技术参数清单",
                "query": """
                列出所有技术参数和性能指标要求:
                1. 参数名称
                2. 参数的技术要求或标准
                3. 是否为必选参数
                请逐项列出
                """
            },
            {
                "name": "技术标准",
                "query": """
                列出招标书中要求遵循的技术标准:
                1. 国家标准(GB/T等)
                2. 行业标准
                3. 国际标准
                4. 其他参考标准
                说明每个标准的适用范围
                """
            },
            {
                "name": "验收标准",
                "query": """
                说明技术参数的验收标准:
                1. 如何验证参数是否满足要求
                2. 验收方法和测试要求
                3. 不满足参数要求的后果
                """
            }
        ]
        
        results = []
        for q in queries:
            print(f"  - {q['name']}")
            results.append({"query": q['name'], "result": None})
        
        return results
    
    def query_commercial_terms(self) -> List[Dict]:
        """查询商务条款"""
        print("\n[4/5] 正在提取商务条款...")
        
        queries = [
            {
                "name": "价格和金额",
                "query": """
                提取所有与价格和金额相关的要求:
                1. 投标报价要求
                2. 投标保证金
                3. 履约保证金
                4. 其他费用要求
                包括金额、缴纳方式、退还条件等
                """
            },
            {
                "name": "付款条件",
                "query": """
                说明付款相关条款:
                1. 付款方式
                2. 付款比例和时间节点
                3. 付款条件
                """
            },
            {
                "name": "交付和时间",
                "query": """
                提取时间相关要求:
                1. 交付期限
                2. 实施周期
                3. 关键时间节点
                4. 延期的后果
                """
            },
            {
                "name": "质保和服务",
                "query": """
                说明质保和服务要求:
                1. 质保期限
                2. 质保内容
                3. 售后服务要求
                4. 培训要求
                """
            }
        ]
        
        results = []
        for q in queries:
            print(f"  - {q['name']}")
            results.append({"query": q['name'], "result": None})
        
        return results
    
    def query_critical_items(self) -> List[Dict]:
        """查询关键否决项和重要事项"""
        print("\n[5/5] 正在提取关键否决项...")
        
        queries = [
            {
                "name": "否决条款",
                "query": """
                列出所有可能导致投标被否决的条款:
                1. 资格性否决项
                2. 符合性否决项
                3. 其他否决情形
                请明确说明触发否决的条件
                """
            },
            {
                "name": "重要注意事项",
                "query": """
                列出投标过程中的重要注意事项:
                1. 文件密封要求
                2. 投标截止时间
                3. 澄清和修改
                4. 投标保密要求
                5. 其他重要提示
                """
            }
        ]
        
        results = []
        for q in queries:
            print(f"  - {q['name']}")
            results.append({"query": q['name'], "result": None})
        
        return results
    
    def run_complete_analysis(self):
        """执行完整分析"""
        print("=" * 60)
        print("招标书完整性分析开始")
        print(f"分析目录: {self.root_dir}")
        print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # 加载搜索引擎
        if not self.load_search_engine():
            print("ERROR: 无法加载搜索引擎,请检查GraphRAG索引是否已构建")
            return False
        
        # 执行各类查询
        self.results["qualifications"] = self.query_qualifications()
        self.results["scoring_standards"] = self.query_scoring_standards()
        self.results["technical_requirements"] = self.query_technical_requirements()
        self.results["commercial_terms"] = self.query_commercial_terms()
        self.results["critical_items"] = self.query_critical_items()
        
        # 记录元数据
        self.results["metadata"] = {
            "analysis_time": datetime.now().isoformat(),
            "root_dir": str(self.root_dir),
            "total_queries": sum(len(v) for v in self.results.values() if isinstance(v, list))
        }
        
        print("\n" + "=" * 60)
        print("分析完成!")
        print("=" * 60)
        
        return True
    
    def export_results(self, output_file: str):
        """导出结果到Excel"""
        print(f"\n正在导出结果到: {output_file}")
        
        try:
            with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
                # 1. 资质要求表
                df_qual = pd.DataFrame({
                    "序号": [],
                    "资质类别": [],
                    "资质名称": [],
                    "等级要求": [],
                    "必选/可选": [],
                    "证明文件": [],
                    "不满足后果": [],
                    "原文出处": []
                })
                df_qual.to_excel(writer, sheet_name="投标资质", index=False)
                
                # 2. 评分标准表
                df_score = pd.DataFrame({
                    "一级维度": [],
                    "二级维度": [],
                    "评分项": [],
                    "分值": [],
                    "评分标准": [],
                    "证明材料": [],
                    "原文出处": []
                })
                df_score.to_excel(writer, sheet_name="评分标准", index=False)
                
                # 3. 技术要求表
                df_tech = pd.DataFrame({
                    "序号": [],
                    "参数名称": [],
                    "技术要求": [],
                    "必选/可选": [],
                    "验收标准": [],
                    "不满足后果": [],
                    "原文出处": []
                })
                df_tech.to_excel(writer, sheet_name="技术要求", index=False)
                
                # 4. 商务条款表
                df_comm = pd.DataFrame({
                    "类别": [],
                    "条款内容": [],
                    "具体要求": [],
                    "时间/金额": [],
                    "原文出处": []
                })
                df_comm.to_excel(writer, sheet_name="商务条款", index=False)
                
                # 5. 关键事项表
                df_crit = pd.DataFrame({
                    "类别": [],
                    "内容": [],
                    "重要程度": [],
                    "说明": []
                })
                df_crit.to_excel(writer, sheet_name="关键事项", index=False)
                
                # 6. 查询记录
                df_log = pd.DataFrame({
                    "查询类别": [],
                    "查询名称": [],
                    "查询内容": [],
                    "查询时间": []
                })
                df_log.to_excel(writer, sheet_name="查询记录", index=False)
            
            print(f"✓ 结果已导出: {output_file}")
            print("\n请在Excel中填充实际的查询结果内容")
            return True
            
        except Exception as e:
            print(f"✗ 导出失败: {e}")
            return False
    
    def save_json_results(self, output_file: str):
        """保存JSON格式结果"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, ensure_ascii=False, indent=2)
            print(f"✓ JSON结果已保存: {output_file}")
            return True
        except Exception as e:
            print(f"✗ 保存JSON失败: {e}")
            return False


def main():
    parser = argparse.ArgumentParser(
        description="招标书标准查询套件 - 自动提取资质、评分、参数等关键信息"
    )
    parser.add_argument(
        "--root",
        type=str,
        required=True,
        help="GraphRAG项目根目录"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="tender_analysis_report.xlsx",
        help="输出文件路径 (默认: tender_analysis_report.xlsx)"
    )
    parser.add_argument(
        "--json",
        type=str,
        default="tender_analysis_results.json",
        help="JSON输出文件路径 (默认: tender_analysis_results.json)"
    )
    
    args = parser.parse_args()
    
    # 创建查询套件实例
    suite = TenderQuerySuite(args.root)
    
    # 执行完整分析
    success = suite.run_complete_analysis()
    
    if success:
        # 导出结果
        suite.export_results(args.output)
        suite.save_json_results(args.json)
        
        print("\n" + "=" * 60)
        print("注意事项:")
        print("1. 导出的Excel文件包含标准表格结构")
        print("2. 需要根据实际查询结果填充内容")
        print("3. 建议人工复核关键信息的准确性")
        print("4. 可使用JSON文件进行程序化处理")
        print("=" * 60)
        
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())

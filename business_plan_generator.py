#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
商业计划生成器 - 生成专业的商业计划文档
"""

import os
import json
from datetime import datetime
from business_analyzer import BusinessAnalyzer

class BusinessPlanGenerator:
    """商业计划生成器"""
    
    def __init__(self):
        self.analyzer = BusinessAnalyzer()
    
    def generate_plan(self, project_data: dict, template: str = "lean-canvas") -> str:
        """生成商业计划"""
        
        # 分析项目
        analysis = self.analyzer.analyze_project(project_data)
        
        # 根据模板生成计划
        if template == "lean-canvas":
            return self._generate_lean_canvas(analysis)
        elif template == "traditional":
            return self._generate_traditional_plan(analysis)
        else:
            return self._generate_custom_plan(analysis, template)
    
    def _generate_lean_canvas(self, analysis) -> str:
        """生成精益画布格式"""
        
        plan = f"""
# {analysis.project_name} - 精益画布

## 1. 问题
{self._identify_problems(analysis)}

## 2. 解决方案
{self._identify_solutions(analysis)}

## 3. 关键指标
- 可行性分数: {analysis.feasibility_score}/100
- 风险等级: {analysis.risk_level}
- 预计盈亏平衡时间: {self._get_breakeven_time(analysis)}

## 4. 独特价值
{analysis.competitive_advantage}

## 5. 优势
{self._identify_strengths(analysis)}

## 6. 成本结构
"""
        for category, amount in analysis.estimated_investment.items():
            plan += f"- {category}: ¥{amount:,.0f}\n"
        
        plan += f"""
## 7. 收入来源
{self._identify_revenue_sources(analysis)}

## 8. 关键合作伙伴
{self._identify_partners(analysis)}

## 9. 关键活动
{self._identify_key_activities(analysis)}

## 10. 关键资源
{self._identify_key_resources(analysis)}

## 建议行动
"""
        for i, rec in enumerate(analysis.recommendations, 1):
            plan += f"{i}. {rec}\n"
        
        return plan
    
    def _generate_traditional_plan(self, analysis) -> str:
        """生成传统商业计划格式"""
        
        plan = f"""
# {analysis.project_name} - 商业计划书

## 1. 执行摘要
{self._generate_executive_summary(analysis)}

## 2. 公司概述
{self._generate_company_overview(analysis)}

## 3. 市场分析
{self._generate_market_analysis(analysis)}

## 4. 产品与服务
{self._generate_product_service(analysis)}

## 5. 营销策略
{self._generate_marketing_strategy(analysis)}

## 6. 管理团队
{self._generate_management_team(analysis)}

## 7. 财务计划
{self._generate_financial_plan(analysis)}

## 8. 风险分析
{self._generate_risk_analysis(analysis)}

## 9. 实施计划
{self._generate_implementation_plan(analysis)}

## 10. 结论
{self._generate_conclusion(analysis)}
"""
        return plan
    
    def _identify_problems(self, analysis) -> str:
        """识别问题"""
        problems = []
        if analysis.feasibility_score < 60:
            problems.append("市场可行性较低")
        if analysis.risk_level == "高风险":
            problems.append("项目风险较高")
        if len(analysis.recommendations) > 3:
            problems.append("需要多个方面的改进")
        
        if not problems:
            problems.append("市场机会明确，但需要精细化运营")
        
        return "、".join(problems) + "。"
    
    def _identify_solutions(self, analysis) -> str:
        """识别解决方案"""
        return analysis.competitive_advantage + "。通过创新商业模式解决市场痛点。"
    
    def _get_breakeven_time(self, analysis) -> str:
        """获取盈亏平衡时间"""
        if analysis.risk_level == "低风险":
            return "3-6个月"
        elif analysis.risk_level == "中等风险":
            return "6-12个月"
        else:
            return "12-18个月"
    
    def _identify_strengths(self, analysis) -> str:
        """识别优势"""
        strengths = []
        if analysis.feasibility_score >= 80:
            strengths.append("高可行性")
        if analysis.risk_level == "低风险":
            strengths.append("低风险")
        if len(analysis.recommendations) <= 2:
            strengths.append("执行路径清晰")
        
        return "、".join(strengths) if strengths else "需要进一步强化竞争优势。"
    
    def _identify_revenue_sources(self, analysis) -> str:
        """识别收入来源"""
        return "多元化收入模式，包括平台佣金、广告收入和数据服务。"
    
    def _identify_partners(self, analysis) -> str:
        """识别合作伙伴"""
        return "高校后勤部门、餐饮品牌商、技术服务提供商。"
    
    def _identify_key_activities(self, analysis) -> str:
        """识别关键活动"""
        return "平台开发、市场推广、商户管理、用户服务。"
    
    def _identify_key_resources(self, analysis) -> str:
        """识别关键资源"""
        return "技术团队、高校资源、品牌影响力、用户数据。"
    
    def _generate_executive_summary(self, analysis) -> str:
        """生成执行摘要"""
        return f"""
{analysis.project_name}是一个专注于{analysis.market_opportunity}的创新项目。
项目可行性评分为{analysis.feasibility_score}/100，风险等级为{analysis.risk_level}。
通过{analysis.competitive_advantage}，项目有望在{self._get_breakeven_time(analysis)}内实现盈亏平衡。
"""
    
    def _generate_company_overview(self, analysis) -> str:
        """生成公司概述"""
        return f"""
公司致力于打造{analysis.project_name}，通过创新商业模式解决市场痛点。
项目总投资约{sum(analysis.estimated_investment.values()):,.0f}元，计划分阶段实施。
"""
    
    def _generate_market_analysis(self, analysis) -> str:
        """生成市场分析"""
        return f"""
{analysis.market_opportunity}
目标市场明确，具有良好的发展前景和增长潜力。
"""
    
    def _generate_product_service(self, analysis) -> str:
        """生成产品服务描述"""
        return f"""
核心产品包括：{analysis.competitive_advantage}
通过{analysis.competitive_advantage}为用户提供优质服务。
"""
    
    def _generate_marketing_strategy(self, analysis) -> str:
        """生成营销策略"""
        return f"""
采用数字化营销策略，重点推广：
1. 校园推广活动
2. 社交媒体营销
3. 口碑传播
4. 合作伙伴推广
"""
    
    def _generate_management_team(self, analysis) -> str:
        """生成管理团队描述"""
        return f"""
核心团队具备丰富的行业经验和专业能力，
能够有效推动项目实施和发展。
"""
    
    def _generate_financial_plan(self, analysis) -> str:
        """生成财务计划"""
        financial_info = f"""
投资预算：
"""
        for category, amount in analysis.estimated_investment.items():
            financial_info += f"- {category}: ¥{amount:,.0f}\n"
        
        financial_info += f"""
总投资: ¥{sum(analysis.estimated_investment.values()):,.0f}
预计盈亏平衡时间: {self._get_breakeven_time(analysis)}
"""
        return financial_info
    
    def _generate_risk_analysis(self, analysis) -> str:
        """生成风险分析"""
        return f"""
主要风险：{analysis.risk_level}
应对措施：{analysis.recommendations[0] if analysis.recommendations else '制定详细的风险管理计划'}
"""
    
    def _generate_implementation_plan(self, analysis) -> str:
        """生成实施计划"""
        plan = "实施时间表：\n"
        for phase, duration in analysis.timeline.items():
            plan += f"- {phase}: {duration}\n"
        return plan
    
    def _generate_conclusion(self, analysis) -> str:
        """生成结论"""
        return f"""
{analysis.project_name}具有良好的发展前景和市场机会，
通过{analysis.competitive_advantage}，
有望在{self._get_breakeven_time(analysis)}内实现盈利。
建议{analysis.recommendations[0] if analysis.recommendations else '立即启动项目'}。
"""
    
    def save_plan(self, plan: str, filename: str = None) -> str:
        """保存商业计划到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"business_plan_{timestamp}.md"
        
        filepath = os.path.join(os.path.dirname(__file__), filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(plan)
        
        return filepath

def main():
    """示例使用"""
    
    # 示例项目数据
    project_data = {
        "name": "吾肆高校生活服务平台",
        "industry": "餐饮",
        "description": "专注于高校食堂、超市及大学生生活服务，采用'档口即品牌，吾肆即平台'的创新模式",
        "target_market": "高校学生和教职工",
        "revenue_streams": ["平台佣金", "广告收入", "数据服务"],
        "team_size": 3,
        "team_experience": "丰富",
        "available_funds": 150000,
        "estimated_cost": 100000,
        "tech_requirements": ["网站", "APP", "小程序"],
        "unique_features": ["高校专属", "生活服务整合", "品牌化档口"]
    }
    
    # 创建生成器
    generator = BusinessPlanGenerator()
    
    # 生成精益画布
    lean_canvas = generator.generate_plan(project_data, "lean-canvas")
    print("📋 精益画布:")
    print(lean_canvas)
    
    # 保存文档
    filepath = generator.save_plan(lean_canvas, "吾肆项目_精益画布.md")
    print(f"\n💾 文档已保存至: {filepath}")

if __name__ == "__main__":
    main()
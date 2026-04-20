#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
商业分析器 - 分析创业项目的可行性和风险
"""

import json
import re
from typing import Dict, List, Any
from dataclasses import dataclass
from datetime import datetime

@dataclass
class BusinessAnalysis:
    """商业分析结果"""
    project_name: str
    feasibility_score: float
    risk_level: str
    market_opportunity: str
    competitive_advantage: str
    recommendations: List[str]
    estimated_investment: Dict[str, float]
    timeline: Dict[str, str]
    
class BusinessAnalyzer:
    """商业分析器主类"""
    
    def __init__(self):
        self.industry_data = {
            "餐饮": {
                "startup_cost": 50000,
                "breakeven_month": 6,
                "success_rate": 0.3
            },
            "教育": {
                "startup_cost": 30000,
                "breakeven_month": 4,
                "success_rate": 0.5
            },
            "技术服务": {
                "startup_cost": 20000,
                "breakeven_month": 3,
                "success_rate": 0.6
            }
        }
    
    def analyze_project(self, project_data: Dict[str, Any]) -> BusinessAnalysis:
        """分析商业项目"""
        
        # 提取关键信息
        project_name = project_data.get("name", "未命名项目")
        industry = project_data.get("industry", "餐饮")
        description = project_data.get("description", "")
        
        # 计算可行性分数
        feasibility_score = self._calculate_feasibility(project_data)
        
        # 评估风险等级
        risk_level = self._assess_risk(project_data)
        
        # 分析市场机会
        market_opportunity = self._analyze_market_opportunity(project_data)
        
        # 分析竞争优势
        competitive_advantage = self._analyze_competitive_advantage(project_data)
        
        # 生成建议
        recommendations = self._generate_recommendations(project_data)
        
        # 估算投资
        estimated_investment = self._estimate_investment(project_data, industry)
        
        # 制定时间线
        timeline = self._create_timeline(project_data)
        
        return BusinessAnalysis(
            project_name=project_name,
            feasibility_score=feasibility_score,
            risk_level=risk_level,
            market_opportunity=market_opportunity,
            competitive_advantage=competitive_advantage,
            recommendations=recommendations,
            estimated_investment=estimated_investment,
            timeline=timeline
        )
    
    def _calculate_feasibility(self, project_data: Dict[str, Any]) -> float:
        """计算可行性分数 (0-100)"""
        
        factors = {
            "市场需求": self._score_market_demand(project_data),
            "商业模式": self._score_business_model(project_data),
            "团队能力": self._score_team_capability(project_data),
            "资金充足": self._score_funding(project_data),
            "技术可行性": self._score_technical_feasibility(project_data)
        }
        
        # 加权平均
        weights = {
            "市场需求": 0.3,
            "商业模式": 0.25,
            "团队能力": 0.2,
            "资金充足": 0.15,
            "技术可行性": 0.1
        }
        
        total_score = sum(factors[key] * weights[key] for key in factors)
        return round(total_score, 1)
    
    def _score_market_demand(self, project_data: Dict[str, Any]) -> float:
        """评估市场需求 (0-100)"""
        description = project_data.get("description", "").lower()
        
        # 关键词分析
        positive_keywords = ["高校", "大学生", "刚需", "高频", "稳定", "增长"]
        negative_keywords = ["竞争激烈", "饱和", "替代品", "风险"]
        
        score = 50  # 基础分
        
        for keyword in positive_keywords:
            if keyword in description:
                score += 10
        
        for keyword in negative_keywords:
            if keyword in description:
                score -= 15
        
        return min(max(score, 0), 100)
    
    def _score_business_model(self, project_data: Dict[str, Any]) -> float:
        """评估商业模式 (0-100)"""
        # 简化的商业模式评估
        revenue_streams = project_data.get("revenue_streams", [])
        
        if len(revenue_streams) >= 3:
            return 80
        elif len(revenue_streams) >= 2:
            return 65
        elif len(revenue_streams) >= 1:
            return 50
        else:
            return 30
    
    def _score_team_capability(self, project_data: Dict[str, Any]) -> float:
        """评估团队能力 (0-100)"""
        # 简化的团队能力评估
        team_size = project_data.get("team_size", 1)
        experience = project_data.get("team_experience", "一般")
        
        if team_size >= 3 and experience == "丰富":
            return 90
        elif team_size >= 2 and experience == "较好":
            return 70
        elif team_size >= 1 and experience == "一般":
            return 50
        else:
            return 30
    
    def _score_funding(self, project_data: Dict[str, Any]) -> float:
        """评估资金充足度 (0-100)"""
        available_funds = project_data.get("available_funds", 0)
        estimated_cost = project_data.get("estimated_cost", 100000)
        
        if available_funds >= estimated_cost * 1.5:
            return 100
        elif available_funds >= estimated_cost:
            return 80
        elif available_funds >= estimated_cost * 0.5:
            return 60
        else:
            return 30
    
    def _score_technical_feasibility(self, project_data: Dict[str, Any]) -> float:
        """评估技术可行性 (0-100)"""
        tech_requirements = project_data.get("tech_requirements", [])
        
        if len(tech_requirements) == 0:
            return 90  # 无技术要求
        
        simple_techs = ["网站", "APP", "小程序", "系统"]
        complex_techs = ["AI", "大数据", "区块链", "机器学习"]
        
        has_complex = any(tech in complex_techs for tech in tech_requirements)
        has_simple = any(tech in simple_techs for tech in tech_requirements)
        
        if has_complex and has_simple:
            return 70
        elif has_complex:
            return 50
        elif has_simple:
            return 85
        else:
            return 80
    
    def _assess_risk(self, project_data: Dict[str, Any]) -> str:
        """评估风险等级"""
        feasibility_score = self._calculate_feasibility(project_data)
        
        if feasibility_score >= 80:
            return "低风险"
        elif feasibility_score >= 60:
            return "中等风险"
        elif feasibility_score >= 40:
            return "较高风险"
        else:
            return "高风险"
    
    def _analyze_market_opportunity(self, project_data: Dict[str, Any]) -> str:
        """分析市场机会"""
        industry = project_data.get("industry", "餐饮")
        target_market = project_data.get("target_market", "")
        
        if "高校" in target_market and "大学生" in target_market:
            return "目标市场明确，高校学生群体消费稳定，市场机会良好"
        elif industry in ["技术服务", "教育"]:
            return "行业发展前景良好，技术驱动型项目有较大发展空间"
        else:
            return "市场机会存在，但需要进一步细分目标客户群体"
    
    def _analyze_competitive_advantage(self, project_data: Dict[str, Any]) -> str:
        """分析竞争优势"""
        unique_features = project_data.get("unique_features", [])
        
        if len(unique_features) >= 3:
            return "竞争优势明显，具备多个差异化特点"
        elif len(unique_features) >= 2:
            return "有一定竞争优势，主要特色突出"
        elif len(unique_features) >= 1:
            return "竞争优势一般，需要强化特色"
        else:
            return "竞争优势不明显，需要重新定位"
    
    def _generate_recommendations(self, project_data: Dict[str, Any]) -> List[str]:
        """生成建议"""
        recommendations = []
        
        # 基于可行性分数生成建议
        feasibility_score = self._calculate_feasibility(project_data)
        
        if feasibility_score < 60:
            recommendations.append("建议先进行市场调研，明确目标客户需求")
        
        if len(project_data.get("revenue_streams", [])) < 2:
            recommendations.append("建议拓展收入来源，降低单一收入风险")
        
        if project_data.get("team_size", 0) < 2:
            recommendations.append("建议组建核心团队，弥补能力短板")
        
        # 通用建议
        recommendations.extend([
            "制定详细的执行计划和时间表",
            "建立关键绩效指标(KPI)监控体系",
            "定期评估和调整商业模式"
        ])
        
        return recommendations
    
    def _estimate_investment(self, project_data: Dict[str, Any], industry: str) -> Dict[str, float]:
        """估算投资需求"""
        base_cost = self.industry_data.get(industry, {}).get("startup_cost", 50000)
        
        return {
            "固定成本": base_cost * 0.6,
            "可变成本": base_cost * 0.3,
            "营销费用": base_cost * 0.1
        }
    
    def _create_timeline(self, project_data: Dict[str, Any]) -> Dict[str, str]:
        """制定项目时间线"""
        return {
            "市场调研": "1-2个月",
            "产品开发": "3-6个月",
            "团队组建": "1个月",
            "测试验证": "1-2个月",
            "正式运营": "6个月后"
        }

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
    
    # 创建分析器
    analyzer = BusinessAnalyzer()
    
    # 进行分析
    result = analyzer.analyze_project(project_data)
    
    # 输出结果
    print(f"📊 {result.project_name} 商业分析报告")
    print("=" * 50)
    print(f"🎯 可行性分数: {result.feasibility_score}/100")
    print(f"⚠️  风险等级: {result.risk_level}")
    print(f"💡 市场机会: {result.market_opportunity}")
    print(f"🏆 竞争优势: {result.competitive_advantage}")
    print("\n💼 投资估算:")
    for category, amount in result.estimated_investment.items():
        print(f"  - {category}: ¥{amount:,.0f}")
    print("\n📅 时间规划:")
    for phase, duration in result.timeline.items():
        print(f"  - {phase}: {duration}")
    print("\n🎯 核心建议:")
    for i, rec in enumerate(result.recommendations, 1):
        print(f"  {i}. {rec}")

if __name__ == "__main__":
    main()
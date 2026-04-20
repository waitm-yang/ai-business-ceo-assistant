#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web界面 - 提供简单的Web界面来使用商业分析工具
"""

from flask import Flask, render_template, request, jsonify
import json
from business_analyzer import BusinessAnalyzer
from business_plan_generator import BusinessPlanGenerator

app = Flask(__name__)

# 初始化工具
analyzer = BusinessAnalyzer()
plan_generator = BusinessPlanGenerator()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_project():
    """分析项目"""
    try:
        data = request.get_json()
        result = analyzer.analyze_project(data)
        
        # 转换为字典格式
        analysis_dict = {
            'project_name': result.project_name,
            'feasibility_score': result.feasibility_score,
            'risk_level': result.risk_level,
            'market_opportunity': result.market_opportunity,
            'competitive_advantage': result.competitive_advantage,
            'recommendations': result.recommendations,
            'estimated_investment': result.estimated_investment,
            'timeline': result.timeline
        }
        
        return jsonify({
            'success': True,
            'data': analysis_dict
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/generate_plan', methods=['POST'])
def generate_plan():
    """生成商业计划"""
    try:
        data = request.get_json()
        template = data.get('template', 'lean-canvas')
        
        plan = plan_generator.generate_plan(data, template)
        filename = f"business_plan_{data.get('name', 'unnamed')}_{template}.md"
        filepath = plan_generator.save_plan(plan, filename)
        
        return jsonify({
            'success': True,
            'plan': plan,
            'filename': filename,
            'filepath': filepath
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/templates')
def get_templates():
    """获取可用模板"""
    templates = [
        {'id': 'lean-canvas', 'name': '精益画布', 'description': '适合初创企业快速验证商业模式'},
        {'id': 'traditional', 'name': '传统商业计划', 'description': '适合需要详细商业计划的项目'}
    ]
    
    return jsonify({'templates': templates})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
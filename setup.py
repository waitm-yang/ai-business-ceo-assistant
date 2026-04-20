#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安装脚本 - AI Business CEO Assistant
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="ai-business-ceo-assistant",
    version="1.0.0",
    author="AI Business CEO Assistant",
    author_email="waitm@vip.qq.com",
    description="一个专门为创业者和AI CEO设计的商业分析和AI管理助手工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/waitm-yang/ai-business-ceo-assistant",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Office/Business :: Financial",
        "Topic :: Office/Business :: Financial :: Investment",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": ["pytest>=6.0.0", "pytest-cov>=2.12.0"],
        "web": ["flask>=2.0.0", "fastapi>=0.68.0"],
    },
    entry_points={
        "console_scripts": [
            "business-analyzer=business_analyzer:main",
            "business-plan-generator=business_plan_generator:main",
            "ai-ceo-web=web_interface:app",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.json"],
    },
    keywords="business analysis, startup, entrepreneurship, ai assistant, business plan",
    project_urls={
        "Bug Reports": "https://github.com/waitm-yang/ai-business-ceo-assistant/issues",
        "Source": "https://github.com/waitm-yang/ai-business-ceo-assistant",
        "Documentation": "https://github.com/waitm-yang/ai-business-ceo-assistant/blob/main/README.md",
    },
)
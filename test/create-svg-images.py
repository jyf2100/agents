#!/usr/bin/env python3
"""
Create SVG images for perfect Chinese text rendering
"""

import os

def create_svg_context_strategy():
    """Create Context Strategy as SVG"""
    svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect width="1920" height="1080" fill="url(#grad1)"/>

    <!-- Title -->
    <text x="960" y="200" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="72"
          font-weight="bold" text-anchor="middle" fill="white">分层上下文策略</text>

    <!-- Three circles -->
    <!-- Circle 1 -->
    <circle cx="480" cy="540" r="150" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="5"/>
    <text x="480" y="490" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="48"
          font-weight="bold" text-anchor="middle" fill="white">项目层</text>
    <text x="480" y="550" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">架构概览</text>
    <text x="480" y="590" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">依赖关系</text>

    <!-- Circle 2 -->
    <circle cx="960" cy="540" r="150" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="5"/>
    <text x="960" y="490" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="48"
          font-weight="bold" text-anchor="middle" fill="white">模块层</text>
    <text x="960" y="550" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">服务边界</text>
    <text x="960" y="590" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">API契约</text>

    <!-- Circle 3 -->
    <circle cx="1440" cy="540" r="150" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="5"/>
    <text x="1440" y="490" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="48"
          font-weight="bold" text-anchor="middle" fill="white">任务层</text>
    <text x="1440" y="550" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">当前焦点</text>
    <text x="1440" y="590" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          text-anchor="middle" fill="white">重构范围</text>
</svg>'''

    with open('images/01-context-strategy.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)

def create_svg_code_review():
    """Create Code Review Comparison as SVG"""
    svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
    <rect width="1920" height="1080" fill="white"/>

    <!-- Title -->
    <text x="960" y="150" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="60"
          font-weight="bold" text-anchor="middle" fill="#2c3e50">AI赋能的代码审查</text>

    <!-- Before Section -->
    <rect x="100" y="250" width="700" height="500" rx="20" fill="#ffeeee" stroke="#e74c3c" stroke-width="3"/>
    <text x="450" y="320" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          font-weight="bold" text-anchor="middle" fill="#e74c3c">传统审查 ❌</text>

    <text x="150" y="400" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 平均时间: 2小时</text>
    <text x="150" y="450" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 发现Bug: 60%</text>
    <text x="150" y="500" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 格式问题: 反复修改</text>
    <text x="150" y="550" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 团队满意度: ⭐⭐</text>

    <!-- Arrow -->
    <text x="960" y="500" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="72"
          font-weight="bold" text-anchor="middle" fill="#3498db">→</text>

    <!-- After Section -->
    <rect x="1120" y="250" width="700" height="500" rx="20" fill="#eeffee" stroke="#27ae60" stroke-width="3"/>
    <text x="1470" y="320" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="36"
          font-weight="bold" text-anchor="middle" fill="#27ae60">AI辅助审查 ✅</text>

    <text x="1170" y="400" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 平均时间: 30分钟</text>
    <text x="1170" y="450" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 发现Bug: 90%</text>
    <text x="1170" y="500" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 格式问题: 自动修复</text>
    <text x="1170" y="550" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28" fill="#333">• 团队满意度: ⭐⭐⭐⭐⭐</text>
</svg>'''

    with open('images/02-code-review-comparison.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)

def create_svg_performance_metrics():
    """Create Performance Metrics as SVG"""
    svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
    <rect width="1920" height="1080" fill="#2c3e50"/>

    <!-- Title -->
    <text x="960" y="150" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="60"
          font-weight="bold" text-anchor="middle" fill="white">Claude Code 效果数据</text>

    <!-- Grid of metrics -->
    <!-- Metric 1 -->
    <rect x="200" y="250" width="600" height="250" rx="20" fill="rgba(52,73,94,0.3)"/>
    <text x="500" y="360" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="96"
          font-weight="bold" text-anchor="middle" fill="#3498db">10小时</text>
    <text x="500" y="420" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="white">每周节省时间</text>
    <text x="500" y="460" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="#ccc">用于学习新技术</text>

    <!-- Metric 2 -->
    <rect x="1120" y="250" width="600" height="250" rx="20" fill="rgba(52,73,94,0.3)"/>
    <text x="1420" y="360" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="96"
          font-weight="bold" text-anchor="middle" fill="#3498db">60%</text>
    <text x="1420" y="420" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="white">代码审查时间减少</text>
    <text x="1420" y="460" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="#ccc">专注架构讨论</text>

    <!-- Metric 3 -->
    <rect x="200" y="550" width="600" height="250" rx="20" fill="rgba(52,73,94,0.3)"/>
    <text x="500" y="660" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="96"
          font-weight="bold" text-anchor="middle" fill="#3498db">3天</text>
    <text x="500" y="720" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="white">微服务重构时间</text>
    <text x="500" y="760" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="#ccc">原计划2周</text>

    <!-- Metric 4 -->
    <rect x="1120" y="550" width="600" height="250" rx="20" fill="rgba(52,73,94,0.3)"/>
    <text x="1420" y="660" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="96"
          font-weight="bold" text-anchor="middle" fill="#3498db">300%</text>
    <text x="1420" y="720" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="white">系统吞吐量提升</text>
    <text x="1420" y="760" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          text-anchor="middle" fill="#ccc">性能优化成果</text>
</svg>'''

    with open('images/03-performance-metrics.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)

def create_svg_tdd_workflow():
    """Create TDD Workflow as SVG"""
    svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
    <rect width="1920" height="1080" fill="#f8f9fa"/>

    <!-- Title -->
    <text x="960" y="150" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="60"
          font-weight="bold" text-anchor="middle" fill="#2c3e50">TDD的AI加速器</text>

    <!-- Center circle -->
    <circle cx="960" cy="540" r="100" fill="#2c3e50"/>
    <text x="960" y="530" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="32"
          font-weight="bold" text-anchor="middle" fill="white">快速</text>
    <text x="960" y="570" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="32"
          font-weight="bold" text-anchor="middle" fill="white">迭代</text>

    <!-- Four steps -->
    <!-- Step 1: Top -->
    <rect x="810" y="200" width="300" height="120" rx="15" fill="#e74c3c"/>
    <text x="960" y="250" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">编写测试</text>
    <text x="960" y="290" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">AI生成</text>

    <!-- Step 2: Right -->
    <rect x="1400" y="480" width="300" height="120" rx="15" fill="#f39c12"/>
    <text x="1550" y="530" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">运行测试</text>
    <text x="1550" y="570" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">预期失败</text>

    <!-- Step 3: Bottom -->
    <rect x="810" y="760" width="300" height="120" rx="15" fill="#27ae60"/>
    <text x="960" y="810" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">编写代码</text>
    <text x="960" y="850" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">AI辅助实现</text>

    <!-- Step 4: Left -->
    <rect x="220" y="480" width="300" height="120" rx="15" fill="#9b59b6"/>
    <text x="370" y="530" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">重构优化</text>
    <text x="370" y="570" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="28"
          font-weight="bold" text-anchor="middle" fill="white">AI建议</text>

    <!-- Footer -->
    <text x="960" y="1000" font-family="Microsoft YaHei, SimHei, sans-serif" font-size="24"
          text-anchor="middle" fill="#666">测试驱动开发，AI让每个循环都高效</text>
</svg>'''

    with open('images/05-tdd-workflow.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)

def main():
    """Create all SVG images"""
    print("Creating SVG images for perfect Chinese text rendering...")

    os.makedirs('images', exist_ok=True)

    create_svg_context_strategy()
    print("✅ Created 01-context-strategy.svg")

    create_svg_code_review()
    print("✅ Created 02-code-review-comparison.svg")

    create_svg_performance_metrics()
    print("✅ Created 03-performance-metrics.svg")

    create_svg_tdd_workflow()
    print("✅ Created 05-tdd-workflow.svg")

    print("\n✨ SVG images created successfully!")
    print("\n📁 SVG images saved in: images/")
    print("\n💡 SVG format ensures Chinese text renders perfectly in all browsers")

if __name__ == "__main__":
    main()
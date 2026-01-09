#!/usr/bin/env python3
"""
Create images for Claude Code Best Practices article with Chinese font support
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont
import textwrap

# Constants
WIDTH, HEIGHT = 1920, 1080  # HD resolution
FONT_SIZE_LARGE = 72
FONT_SIZE_MEDIUM = 48
FONT_SIZE_SMALL = 36

# Colors
COLORS = {
    'background': '#FFFFFF',
    'text': '#2C3E50',
    'accent': '#3498DB',
    'success': '#27AE60',
    'warning': '#F39C12',
    'danger': '#E74C3C',
    'purple': '#9B59B6',
    'gradient_start': '#667EEA',
    'gradient_end': '#764BA2',
    'light_bg': '#F8F9FA',
    'dark_bg': '#2C3E50'
}

def get_chinese_font(size, bold=False):
    """Get font with Chinese support"""
    # List of Chinese fonts to try
    chinese_fonts = [
        # System Chinese fonts
        '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
        '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        # Fallback to any available font
        '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
        '/usr/share/fonts/truetype/freefont/FreeSans.ttf',
        'arial.ttf',
        'DejaVuSans.ttf'
    ]

    for font_path in chinese_fonts:
        try:
            if os.path.exists(font_path):
                return ImageFont.truetype(font_path, size)
        except:
            continue

    # Create a simple fallback font
    try:
        font = ImageFont.load_default()
        # Try to load with size
        return ImageFont.truetype(font, size)
    except:
        return ImageFont.load_default()

def gradient_fill(draw, top_color, bottom_color, width, height):
    """Create gradient fill"""
    # Convert hex colors to RGB
    top_rgb = tuple(int(top_color[i:i+2], 16) for i in (1, 3, 5))
    bottom_rgb = tuple(int(bottom_color[i:i+2], 16) for i in (1, 3, 5))

    for i in range(height):
        # Calculate intermediate color
        ratio = i / height
        r = int(top_rgb[0] * (1 - ratio) + bottom_rgb[0] * ratio)
        g = int(top_rgb[1] * (1 - ratio) + bottom_rgb[1] * ratio)
        b = int(top_rgb[2] * (1 - ratio) + bottom_rgb[2] * ratio)
        draw.line([(0, i), (width, i)], fill=(r, g, b))

def draw_rounded_rect(draw, bbox, radius, fill=None, outline=None, outline_width=0):
    """Draw rounded rectangle"""
    x1, y1, x2, y2 = bbox
    if radius > 0:
        # Draw corners
        draw.pieslice([(x1, y1), (x1 + 2*radius, y1 + 2*radius)], 180, 270, fill=fill, outline=outline)
        draw.pieslice([(x2 - 2*radius, y1), (x2, y1 + 2*radius)], 270, 360, fill=fill, outline=outline)
        draw.pieslice([(x1, y2 - 2*radius), (x1 + 2*radius, y2)], 90, 180, fill=fill, outline=outline)
        draw.pieslice([(x2 - 2*radius, y2 - 2*radius), (x2, y2)], 0, 90, fill=fill, outline=outline)
        # Draw sides
        draw.rectangle([(x1 + radius, y1), (x2 - radius, y2)], fill=fill, outline=outline)
        draw.rectangle([(x1, y1 + radius), (x2, y2 - radius)], fill=fill, outline=outline)
    else:
        draw.rectangle(bbox, fill=fill, outline=outline, width=outline_width)

def draw_text_centered(draw, text, bbox, font_size=FONT_SIZE_MEDIUM, color=COLORS['text'], bold=False):
    """Draw centered text within bbox"""
    font = get_chinese_font(font_size, bold)
    x1, y1, x2, y2 = bbox
    cx = (x1 + x2) / 2
    cy = (y1 + y2) / 2

    # Handle multiline text
    lines = text.split('\n')
    line_height = font_size * 1.2  # Add some spacing between lines
    total_height = len(lines) * line_height
    start_y = cy - total_height / 2 + line_height / 2

    for i, line in enumerate(lines):
        # Calculate text position for each line
        try:
            # Get text bounding box to properly center it
            bbox_line = font.getbbox(line)
            text_width = bbox_line[2] - bbox_line[0]
            text_height = bbox_line[3] - bbox_line[1]

            # Calculate position
            x = cx
            y = start_y + i * line_height

            # Draw text
            draw.text((x, y), line, font=font, fill=color, anchor='mm')
        except:
            # Fallback for font issues
            draw.text((cx, start_y + i * line_height), line, font=font, fill=color, anchor='mm')

def create_context_strategy():
    """Create Context Management Strategy image"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['background'])
    draw = ImageDraw.Draw(img)

    # Gradient background
    gradient_fill(draw, COLORS['gradient_start'], COLORS['gradient_end'], WIDTH, HEIGHT)

    # Title
    draw_text_centered(draw, "分层上下文策略", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, '#FFFFFF', bold=True)

    # Three circles with Chinese text
    circles = [
        ("项目层", ["架构概览", "依赖关系"], WIDTH * 0.25, HEIGHT * 0.5),
        ("模块层", ["服务边界", "API契约"], WIDTH * 0.5, HEIGHT * 0.5),
        ("任务层", ["当前焦点", "重构范围"], WIDTH * 0.75, HEIGHT * 0.5)
    ]

    for title, desc_lines, cx, cy in circles:
        # Draw circle
        radius = 150
        bbox = [cx - radius, cy - radius, cx + radius, cy + radius]
        draw.ellipse(bbox, fill='#FFFFFF33', outline='#FFFFFF', width=5)

        # Draw title
        draw_text_centered(draw, title, (cx - radius, cy - 80, cx + radius, cy), FONT_SIZE_MEDIUM, '#FFFFFF', bold=True)

        # Draw description lines
        for i, desc in enumerate(desc_lines):
            draw_text_centered(draw, desc, (cx - radius, cy + 20 + i * 50, cx + radius, cy + 70 + i * 50), FONT_SIZE_SMALL, '#FFFFFF')

    return img

def create_code_review_comparison():
    """Create Before/After Code Review comparison"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['background'])
    draw = ImageDraw.Draw(img)

    # Title
    draw_text_centered(draw, "AI赋能的代码审查", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, COLORS['text'], bold=True)

    # Before section
    before_x = 100
    before_box = [before_x, 300, before_x + 700, 700]
    draw_rounded_rect(draw, before_box, 20, fill='#FFEEEE', outline='#E74C3C', outline_width=3)
    draw_text_centered(draw, "传统审查 ❌", (before_x, 320, before_x + 700, 400), FONT_SIZE_MEDIUM, COLORS['danger'], bold=True)

    before_metrics = [
        "平均时间: 2小时",
        "发现Bug: 60%",
        "格式问题: 反复修改",
        "团队满意度: ⭐⭐"
    ]

    y_offset = 450
    for metric in before_metrics:
        draw_text_centered(draw, metric, (before_x, y_offset, before_x + 700, y_offset + 50), FONT_SIZE_SMALL, COLORS['text'])
        y_offset += 60

    # Arrow
    draw_text_centered(draw, "→", (WIDTH/2 - 50, 450, WIDTH/2 + 50, 550), FONT_SIZE_LARGE * 2, COLORS['accent'], bold=True)

    # After section
    after_x = WIDTH - 800
    after_box = [after_x, 300, after_x + 700, 700]
    draw_rounded_rect(draw, after_box, 20, fill='#EEFFEE', outline='#27AE60', outline_width=3)
    draw_text_centered(draw, "AI辅助审查 ✅", (after_x, 320, after_x + 700, 400), FONT_SIZE_MEDIUM, COLORS['success'], bold=True)

    after_metrics = [
        "平均时间: 30分钟",
        "发现Bug: 90%",
        "格式问题: 自动修复",
        "团队满意度: ⭐⭐⭐⭐⭐"
    ]

    y_offset = 450
    for metric in after_metrics:
        draw_text_centered(draw, metric, (after_x, y_offset, after_x + 700, y_offset + 50), FONT_SIZE_SMALL, COLORS['text'])
        y_offset += 60

    return img

def create_performance_metrics():
    """Create Performance Metrics visualization"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['dark_bg'])
    draw = ImageDraw.Draw(img)

    # Title
    draw_text_centered(draw, "Claude Code 效果数据", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, '#FFFFFF', bold=True)

    # 2x2 grid of metrics
    metrics = [
        ("10小时", "每周节省时间", "用于学习新技术"),
        ("60%", "代码审查时间减少", "专注架构讨论"),
        ("3天", "微服务重构时间", "原计划2周"),
        ("300%", "系统吞吐量提升", "性能优化成果")
    ]

    positions = [
        (200, 300),
        (WIDTH/2 + 100, 300),
        (200, 650),
        (WIDTH/2 + 100, 650)
    ]

    for i, (value, label1, label2) in enumerate(metrics):
        x, y = positions[i]

        # Background box
        bbox = [x, y, x + 600, y + 250]
        draw_rounded_rect(draw, bbox, 20, fill='#34495E33')

        # Large number
        draw_text_centered(draw, value, (x, y + 50, x + 600, y + 130), FONT_SIZE_LARGE * 2, COLORS['accent'], bold=True)

        # Labels
        draw_text_centered(draw, label1, (x, y + 130, x + 600, y + 180), FONT_SIZE_SMALL, '#FFFFFF')
        draw_text_centered(draw, label2, (x, y + 180, x + 600, y + 230), FONT_SIZE_SMALL, '#CCCCCC')

    return img

def create_architecture_migration():
    """Create Architecture Migration diagram"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['light_bg'])
    draw = ImageDraw.Draw(img)

    # Title
    draw_text_centered(draw, "架构演进：单体到微服务", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, COLORS['text'], bold=True)

    # Three boxes
    boxes = [
        ("单体应用", "所有功能耦合", 200, 400, '#FFEEEE', '#E74C3C'),
        ("绞杀模式", "逐步替换", WIDTH/2 - 200, 400, '#FFEEAA', '#F39C12'),
        ("微服务架构", "服务解耦", WIDTH - 600, 400, '#EEFFEE', '#27AE60')
    ]

    for i, (title, desc, x, y, bg_color, border_color) in enumerate(boxes):
        # Box
        bbox = [x, y, x + 400, y + 250]
        draw_rounded_rect(draw, bbox, 20, fill=bg_color, outline=border_color, outline_width=3)

        # Text
        draw_text_centered(draw, title, (x, y + 50, x + 400, y + 120), FONT_SIZE_MEDIUM, border_color, bold=True)
        draw_text_centered(draw, desc, (x, y + 120, x + 400, y + 200), FONT_SIZE_SMALL, COLORS['text'])

        # Arrow (except last)
        if i < 2:
            arrow_x = x + 450
            draw_text_centered(draw, "→", (arrow_x, y + 75, arrow_x + 100, y + 175), FONT_SIZE_LARGE, COLORS['accent'], bold=True)

    # Phase labels
    draw_text_centered(draw, "识别边界 → 提取服务 → 数据迁移 → 完全解耦", (0, HEIGHT - 150, WIDTH, HEIGHT - 100), FONT_SIZE_SMALL, COLORS['text'])

    return img

def create_tdd_workflow():
    """Create TDD Workflow diagram"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['light_bg'])
    draw = ImageDraw.Draw(img)

    # Title
    draw_text_centered(draw, "TDD的AI加速器", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, COLORS['text'], bold=True)

    # Center circle
    center_x, center_y = WIDTH/2, HEIGHT/2
    center_radius = 150
    draw.ellipse([center_x - center_radius, center_y - center_radius,
                  center_x + center_radius, center_y + center_radius],
                 fill=COLORS['dark_bg'])
    draw_text_centered(draw, "快速\n迭代", (center_x - center_radius, center_y - 50, center_x + center_radius, center_y + 50), FONT_SIZE_MEDIUM, '#FFFFFF', bold=True)

    # Four steps in cycle
    steps = [
        ("编写测试\nAI生成", '#E74C3C', center_x, 200),
        ("运行测试\n预期失败", '#F39C12', center_x + 350, center_y),
        ("编写代码\nAI辅助实现", '#27AE60', center_x, HEIGHT - 200),
        ("重构优化\nAI建议", '#9B59B6', center_x - 350, center_y)
    ]

    for text, color, x, y in steps:
        # Draw rounded rectangle
        bbox = [x - 150, y - 60, x + 150, y + 60]
        draw_rounded_rect(draw, bbox, 15, fill=color)
        draw_text_centered(draw, text, bbox, FONT_SIZE_SMALL, '#FFFFFF', bold=True)

    # Footer
    draw_text_centered(draw, "测试驱动开发，AI让每个循环都高效", (0, HEIGHT - 100, WIDTH, HEIGHT - 50), FONT_SIZE_SMALL, COLORS['text'])

    return img

def create_team_collaboration():
    """Create Team Collaboration diagram"""
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['gradient_start'])
    draw = ImageDraw.Draw(img)

    # Gradient overlay
    gradient_fill(draw, COLORS['gradient_start'], COLORS['gradient_end'], WIDTH, HEIGHT)

    # Title
    draw_text_centered(draw, "团队协作新范式", (0, 100, WIDTH, 200), FONT_SIZE_LARGE, '#FFFFFF', bold=True)

    # 3x2 grid of team members
    members = [
        ("开发者", "专注创造"),
        ("AI助手", "处理重复"),
        ("架构师", "设计决策"),
        ("测试工程师", "质量保证"),
        ("知识库", "智能文档"),
        ("CI/CD", "自动化")
    ]

    positions = [
        (WIDTH * 0.17, HEIGHT * 0.4),
        (WIDTH * 0.5, HEIGHT * 0.4),
        (WIDTH * 0.83, HEIGHT * 0.4),
        (WIDTH * 0.17, HEIGHT * 0.7),
        (WIDTH * 0.5, HEIGHT * 0.7),
        (WIDTH * 0.83, HEIGHT * 0.7)
    ]

    for i, (role, desc) in enumerate(members):
        x, y = positions[i]

        # Background circle
        radius = 100
        draw.ellipse([x - radius, y - radius, x + radius, y + radius],
                    fill='#FFFFFF33', outline='#FFFFFF', width=3)

        # Draw role icon (simplified)
        draw_text_centered(draw, role[0], (x - radius, y - radius, x + radius, y + radius), FONT_SIZE_LARGE * 1.5, '#FFFFFF')

        # Role text
        draw_text_centered(draw, role, (x - 150, y + radius + 20, x + 150, y + radius + 70), FONT_SIZE_MEDIUM, '#FFFFFF', bold=True)

        # Description
        draw_text_centered(draw, desc, (x - 150, y + radius + 70, x + 150, y + radius + 120), FONT_SIZE_SMALL, '#CCCCCC')

    return img

def main():
    """Main function to create all images"""
    print("Creating images for Claude Code Best Practices article (with Chinese font support)...")

    # Create output directory
    output_dir = "images"
    os.makedirs(output_dir, exist_ok=True)

    # Create images
    images = [
        ("01-context-strategy.png", create_context_strategy, "Context Management Strategy"),
        ("02-code-review-comparison.png", create_code_review_comparison, "Before/After Code Review"),
        ("03-performance-metrics.png", create_performance_metrics, "Performance Metrics"),
        ("04-architecture-migration.png", create_architecture_migration, "Architecture Migration"),
        ("05-tdd-workflow.png", create_tdd_workflow, "TDD Workflow"),
        ("06-team-collaboration.png", create_team_collaboration, "Team Collaboration")
    ]

    for filename, create_func, description in images:
        print(f"\nCreating {description}...")
        try:
            img = create_func()
            filepath = os.path.join(output_dir, filename)
            img.save(filepath, 'PNG', quality=95, optimize=True)
            print(f"✅ Saved to {filepath}")
        except Exception as e:
            print(f"❌ Error creating {description}: {e}")
            # Try to create a simple fallback
            try:
                img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['background'])
                draw = ImageDraw.Draw(img)
                draw_text_centered(draw, description, (0, 0, WIDTH, HEIGHT), FONT_SIZE_LARGE, COLORS['text'])
                filepath = os.path.join(output_dir, filename)
                img.save(filepath, 'PNG')
                print(f"⚠️ Created fallback image: {filepath}")
            except Exception as e2:
                print(f"❌ Failed to create fallback: {e2}")

    print("\n✨ All images created!")
    print(f"\n📁 Images saved in: {output_dir}/")

if __name__ == "__main__":
    main()
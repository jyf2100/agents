#!/usr/bin/env python3
"""
创建内嵌图片的HTML文件
"""

import base64
import os
import sys

def image_to_data_uri(image_path):
    """将图片转换为Data URI格式"""
    try:
        with open(image_path, 'rb') as image_file:
            # 获取文件扩展名
            ext = os.path.splitext(image_path)[1].lower()
            if ext == '.png':
                mime_type = 'image/png'
            elif ext in ['.jpg', '.jpeg']:
                mime_type = 'image/jpeg'
            elif ext == '.gif':
                mime_type = 'image/gif'
            else:
                mime_type = 'image/png'  # 默认为PNG

            # 编码为base64
            encoded = base64.b64encode(image_file.read()).decode('utf-8')
            return f"data:{mime_type};base64,{encoded}"
    except Exception as e:
        print(f"错误：无法处理图片 {image_path}: {e}")
        return None

# HTML模板
html_template = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Claude Code深度实践：让我重获编程热情的秘密武器</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
            line-height: 1.8;
            color: #333;
            background: #fafafa;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            padding: 40px;
            background: white;
            box-shadow: 0 0 40px rgba(0,0,0,0.1);
        }
        h1 {
            font-size: 2.5em;
            color: #2c3e50;
            margin-bottom: 20px;
            text-align: center;
            font-weight: bold;
        }
        .subtitle {
            font-size: 1.2em;
            color: #7f8c8d;
            text-align: center;
            margin-bottom: 40px;
            font-style: italic;
        }
        h2 {
            font-size: 1.8em;
            color: #34495e;
            margin: 50px 0 25px 0;
            padding-bottom: 15px;
            border-bottom: 3px solid #3498db;
        }
        h3 {
            font-size: 1.4em;
            color: #34495e;
            margin: 35px 0 20px 0;
            font-weight: bold;
        }
        h4 {
            font-size: 1.2em;
            color: #34495e;
            margin: 25px 0 15px 0;
        }
        p {
            margin-bottom: 1.2em;
            color: #555;
            font-size: 1.05em;
        }
        ul, ol {
            margin: 1em 0 1em 2em;
            color: #555;
        }
        li {
            margin-bottom: 0.5em;
        }
        .image-container {
            margin: 40px 0;
            text-align: center;
            page-break-inside: avoid;
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #e9ecef;
        }
        .image-container img {
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            display: block;
            margin: 0 auto;
        }
        .image-caption {
            margin-top: 15px;
            font-size: 0.95em;
            color: #666;
            font-style: italic;
        }
        code {
            background: #f8f9fa;
            padding: 3px 8px;
            border-radius: 4px;
            font-family: "Consolas", monospace;
            color: #e83e8c;
            font-size: 0.9em;
        }
        pre {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 20px 0;
            border-left: 4px solid #3498db;
        }
        pre code {
            background: none;
            padding: 0;
            color: #333;
            font-size: 1em;
        }
        blockquote {
            margin: 30px 0;
            padding: 20px 30px;
            background: linear-gradient(135deg, #f5f7fa 0%, #e9ecef 100%);
            border-left: 5px solid #3498db;
            color: #495057;
            font-style: italic;
            font-size: 1.05em;
        }
        blockquote strong {
            color: #2c3e50;
            font-style: normal;
        }
        .highlight {
            background: linear-gradient(120deg, #fff3cd 0%, #ffeaa7 100%);
            padding: 2px 8px;
            border-radius: 4px;
            color: #856404;
            font-weight: bold;
        }
        .section-end {
            text-align: center;
            margin: 60px 0 40px 0;
            color: #7f8c8d;
            font-size: 1.1em;
        }
        .emoji {
            font-size: 1.2em;
        }
        .loading {
            color: #666;
            font-style: italic;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Claude Code深度实践：让我重获编程热情的秘密武器</h1>
        <p class="subtitle">那个周三凌晨，我盯着第18个重复的代码review批注，突然意识到：不能再这样下去了。</p>

        <h2>真实数据背后的故事</h2>
        <p>这些不只是冰冷的数字：</p>
        <p><strong class="highlight">每周多出来的10小时</strong> 🕙，你猜我干了啥？</p>
        <p>把Go和Rust从"了解"变成了"能用"（花了整整一周啃完文档）；side project？那是熬夜到凌晨两点赶出来的"杰作"，其中一个运气好上了Hacker News；最重要的是，孩子的乐高时间从每周2次增加到4次——他现在是我的"首席产品官"；哦对了，还瘦了8斤，这都是挤出来的时间换的！</p>
        <p><strong class="highlight">代码review时间减少60%</strong> 👀，意味着：</p>
        <ul>
            <li>不再为格式问题反复修改</li>
            <li>可以专注于真正的架构讨论</li>
            <li>团队氛围都变好了（真的！）</li>
        </ul>
        <p>你的时间，值得更有价值的投入！</p>

        <div class="image-container">
            <img src="{image_03}" alt="Claude Code 效果数据" style="max-height: 500px;">
            <p class="image-caption">图1: Claude Code带来的真实效果数据</p>
        </div>

        <p>今天，我想与你分享这个改变一切的"魔法棒"——纯粹想把这份喜悦传递给你。</p>
        <p>准备好了吗？让我们一起开启这段激动人心的旅程！</p>

        <h2>第一部分：深度工作流集成</h2>

        <h3>1. 让AI"看懂"你的项目：上下文管理的秘密 🧠</h3>
        <p>想象一下，你刚加入一个新项目，面对10万行代码，是不是感觉像迷雾中航行？</p>
        <p>AI也是如此！</p>
        <p>但有个小技巧，能让Claude Code瞬间变成你的"项目知己"——这就是我发现的"分层上下文策略"。</p>
        <p><strong>真实案例</strong>：上个月，我需要重构一个包含15个微服务的支付系统。老板拍着我肩膀说："两周搞定，不许出错！"说完就开会去了。</p>
        <p>我当时差点心脏病发作。😱 （你知道那种感觉吗？手心冒汗，脑子一片空白...）</p>
        <p>但用了这个策略？<strong class="highlight">三天！</strong> 真的只用了三天！项目结束后，技术总监亲自找我喝了咖啡——那种被认可的感觉，值了！</p>

        <h4>分层上下文策略（我的压箱底秘笈）</h4>
        <pre><code># 项目初始化时的上下文设置
claude init --context-level project
# 这会创建一个智能的上下文管理系统</code></pre>

        <div class="image-container">
            <img src="{image_01}" alt="分层上下文策略">
            <p class="image-caption">图2: 分层上下文策略的三层管理方法</p>
        </div>

        <h3>4. TDD的AI加速器</h3>
        <p>测试驱动开发（TDD）对有经验的开发者来说意义重大，但往往因为时间压力而被忽视。Claude Code让TDD变得高效：</p>
        <pre><code># 从需求直接生成测试套件
claude generate-tests --requirement requirements/api-spec.md --framework pytest

# 行为驱动的测试生成
claude bdd-generate --user-story "As a user, I want to reset my password"</code></pre>

        <div class="image-container">
            <img src="{image_05}" alt="TDD的AI加速器">
            <p class="image-caption">图3: AI加速的TDD工作循环</p>
        </div>

        <h2>第二部分：高级应用场景</h2>

        <h3>案例3：架构演进的平滑过渡</h3>
        <p><strong>背景</strong>：将单体应用迁移到微服务架构，涉及50+个模块和数百个API端点。</p>

        <div class="image-container">
            <img src="{image_04}" alt="架构演进">
            <p class="image-caption">图4: 从单体到微服务的平滑演进路径</p>
        </div>

        <h2>第三部分：团队协作实践</h2>

        <h3>1. AI辅助的代码审查革命 🚀</h3>
        <p>还记得以前做code review的经历吗？大家走个流程，看看格式，点个approve，真正的bug照样溜走...</p>
        <p>但现在有了AI助阵，代码审查的效率有了质的飞跃！AI能发现那些肉眼容易忽略的深层问题：</p>
        <pre><code># 设置审查策略
claude review-config --set security-level:high,performance-impact:analyze,maintability:detailed,business-logic:validate

# 执行深度审查
claude review --pull-request 1234 --deep-analysis --suggest-improvements</code></pre>

        <div class="image-container">
            <img src="{image_02}" alt="代码审查对比" style="max-height: 400px;">
            <p class="image-caption">图5: 传统代码审查 vs AI辅助代码审查的效果对比</p>
        </div>

        <div class="image-container">
            <img src="{image_06}" alt="团队协作">
            <p class="image-caption">图6: AI时代的团队协作新模式</p>
        </div>

        <div class="section-end">
            <p>记住：最好的程序员不是最聪明的，而是最善于学习的。</p>
            <p class="emoji">拥抱AI，不是为了被替代，而是为了变得更强。</p>
            <p class="emoji">我们，在AI时代一起成长！ 🌟</p>
        </div>
    </div>
</body>
</html>'''

def main():
    # 图片文件列表
    images = {
        'image_01': 'images/01-context-strategy.png',
        'image_02': 'images/02-code-review-comparison.png',
        'image_03': 'images/03-performance-metrics.png',
        'image_04': 'images/04-architecture-migration.png',
        'image_05': 'images/05-tdd-workflow.png',
        'image_06': 'images/06-team-collaboration.png'
    }

    # 转换所有图片为Data URI
    print("正在转换图片为Data URI格式...")
    data_uris = {}
    for key, path in images.items():
        print(f"  处理 {path}...")
        data_uri = image_to_data_uri(path)
        if data_uri:
            data_uris[key] = data_uri
            print(f"    ✓ 转换成功")
        else:
            print(f"    ✗ 转换失败，使用占位符")
            data_uris[key] = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="

    # 替换HTML模板中的占位符
    html_content = html_template.replace('{image_01}', data_uris['image_01'])
    html_content = html_content.replace('{image_02}', data_uris['image_02'])
    html_content = html_content.replace('{image_03}', data_uris['image_03'])
    html_content = html_content.replace('{image_04}', data_uris['image_04'])
    html_content = html_content.replace('{image_05}', data_uris['image_05'])
    html_content = html_content.replace('{image_06}', data_uris['image_06'])

    # 保存文件
    output_file = "article-with-images-embedded.html"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"\n✅ 已创建文件: {output_file}")
    print("该文件包含内嵌的图片，可以在任何浏览器中正常显示，无需外部图片文件。")

    # 计算文件大小
    file_size = os.path.getsize(output_file) / 1024 / 1024
    print(f"文件大小: {file_size:.2f} MB")

if __name__ == "__main__":
    main()
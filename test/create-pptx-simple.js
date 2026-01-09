const PptxGenJS = require("pptxgenjs");

// Create presentation
let pptx = new PptxGenJS();

// Set default font
pptx.defineLayout({ name: 'A4', width: 10, height: 7.5 });

// Slide 1: Context Management Strategy
let slide1 = pptx.addSlide();
slide1.addText('分层上下文策略', {
    fontSize: 36,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

slide1.background = { color: '667eea' };

// Add three columns
slide1.addText('项目层\n• 架构概览\n• 依赖关系', {
    fontSize: 18,
    color: 'FFFFFF',
    align: 'center',
    x: 1,
    y: 2,
    w: 2.5,
    h: 2,
    fill: { color: '764ba2', transparency: 50 },
    rectRadius: 0.2
});

slide1.addText('模块层\n• 服务边界\n• API契约', {
    fontSize: 18,
    color: 'FFFFFF',
    align: 'center',
    x: 4,
    y: 2,
    w: 2.5,
    h: 2,
    fill: { color: '764ba2', transparency: 50 },
    rectRadius: 0.2
});

slide1.addText('任务层\n• 当前焦点\n• 重构范围', {
    fontSize: 18,
    color: 'FFFFFF',
    align: 'center',
    x: 7,
    y: 2,
    w: 2.5,
    h: 2,
    fill: { color: '764ba2', transparency: 50 },
    rectRadius: 0.2
});

// Slide 2: Before/After Code Review
let slide2 = pptx.addSlide();
slide2.addText('AI赋能的代码审查', {
    fontSize: 32,
    color: '2C3E50',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

// Before column
slide2.addText('传统审查 ❌', {
    fontSize: 24,
    color: 'C0392B',
    bold: true,
    x: 0.5,
    y: 1.5,
    w: 3,
    h: 0.5
});

slide2.addText('• 平均时间: 2小时\n• 发现Bug: 60%\n• 格式问题: 反复修改\n• 团队满意度: ⭐⭐', {
    fontSize: 14,
    color: '333333',
    x: 0.5,
    y: 2,
    w: 3,
    h: 1.5,
    fill: { color: 'FFEEEE' },
    rectRadius: 0.1
});

// After column
slide2.addText('AI辅助审查 ✅', {
    fontSize: 24,
    color: '27AE60',
    bold: true,
    x: 6,
    y: 1.5,
    w: 3,
    h: 0.5
});

slide2.addText('• 平均时间: 30分钟\n• 发现Bug: 90%\n• 格式问题: 自动修复\n• 团队满意度: ⭐⭐⭐⭐⭐', {
    fontSize: 14,
    color: '333333',
    x: 6,
    y: 2,
    w: 3,
    h: 1.5,
    fill: { color: 'EEFFEE' },
    rectRadius: 0.1
});

// Arrow
slide2.addText('→', {
    fontSize: 48,
    color: '3498DB',
    bold: true,
    align: 'center',
    x: 4,
    y: 2.3,
    w: 1.5,
    h: 0.5
});

// Slide 3: Performance Metrics
let slide3 = pptx.addSlide();
slide3.background = { color: '2C3E50' };
slide3.addText('Claude Code 效果数据', {
    fontSize: 32,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

// Metrics in 2x2 grid
slide3.addText('10小时', {
    fontSize: 48,
    color: '3498DB',
    bold: true,
    align: 'center',
    x: 0.5,
    y: 1.5,
    w: 3,
    h: 1,
    fill: { color: '34495E', transparency: 50 },
    rectRadius: 0.2
});

slide3.addText('每周节省时间\n用于学习新技术', {
    fontSize: 14,
    color: 'FFFFFF',
    align: 'center',
    x: 0.5,
    y: 2.5,
    w: 3,
    h: 0.8
});

slide3.addText('60%', {
    fontSize: 48,
    color: '3498DB',
    bold: true,
    align: 'center',
    x: 4,
    y: 1.5,
    w: 3,
    h: 1,
    fill: { color: '34495E', transparency: 50 },
    rectRadius: 0.2
});

slide3.addText('代码审查时间减少\n专注架构讨论', {
    fontSize: 14,
    color: 'FFFFFF',
    align: 'center',
    x: 4,
    y: 2.5,
    w: 3,
    h: 0.8
});

slide3.addText('3天', {
    fontSize: 48,
    color: '3498DB',
    bold: true,
    align: 'center',
    x: 0.5,
    y: 3.5,
    w: 3,
    h: 1,
    fill: { color: '34495E', transparency: 50 },
    rectRadius: 0.2
});

slide3.addText('微服务重构时间\n原计划2周', {
    fontSize: 14,
    color: 'FFFFFF',
    align: 'center',
    x: 0.5,
    y: 4.5,
    w: 3,
    h: 0.8
});

slide3.addText('300%', {
    fontSize: 48,
    color: '3498DB',
    bold: true,
    align: 'center',
    x: 4,
    y: 3.5,
    w: 3,
    h: 1,
    fill: { color: '34495E', transparency: 50 },
    rectRadius: 0.2
});

slide3.addText('系统吞吐量提升\n性能优化成果', {
    fontSize: 14,
    color: 'FFFFFF',
    align: 'center',
    x: 4,
    y: 4.5,
    w: 3,
    h: 0.8
});

// Slide 4: Architecture Migration
let slide4 = pptx.addSlide();
slide4.addText('架构演进：单体到微服务', {
    fontSize: 28,
    color: '2C3E50',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

// Monolith
slide4.addText('单体应用\n所有功能耦合', {
    fontSize: 16,
    color: 'C0392B',
    bold: true,
    align: 'center',
    x: 0.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'FFEEEE' },
    line: { color: 'E74C3C', width: 3 },
    rectRadius: 0.2
});

// Arrow 1
slide4.addText('→', {
    fontSize: 36,
    color: '3498DB',
    align: 'center',
    x: 3,
    y: 2.5,
    w: 1,
    h: 0.5
});

// Strangler
slide4.addText('绞杀模式\n逐步替换', {
    fontSize: 16,
    color: 'D68910',
    bold: true,
    align: 'center',
    x: 4.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'FFEEAA' },
    line: { color: 'F39C12', width: 3 },
    rectRadius: 0.2
});

// Arrow 2
slide4.addText('→', {
    fontSize: 36,
    color: '3498DB',
    align: 'center',
    x: 7,
    y: 2.5,
    w: 1,
    h: 0.5
});

// Microservices
slide4.addText('微服务架构\n服务解耦', {
    fontSize: 16,
    color: '27AE60',
    bold: true,
    align: 'center',
    x: 8.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'EEFFEE' },
    line: { color: '27AE60', width: 3 },
    rectRadius: 0.2
});

// Phase labels
slide4.addText('识别边界 → 提取服务 → 数据迁移 → 完全解耦', {
    fontSize: 14,
    color: '7F8C8D',
    italic: true,
    align: 'center',
    x: 0.5,
    y: 4,
    w: 10,
    h: 0.5
});

// Slide 5: TDD Workflow
let slide5 = pptx.addSlide();
slide5.addText('TDD的AI加速器', {
    fontSize: 28,
    color: '2C3E50',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

// Center circle
slide5.addText('快速迭代', {
    fontSize: 16,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 3.75,
    y: 2.5,
    w: 2.5,
    h: 2.5,
    fill: { color: '2C3E50' },
    shape: pptx.shapes.OVAL
});

// Four steps in cycle
slide5.addText('编写测试\nAI生成', {
    fontSize: 14,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 4,
    y: 0.8,
    w: 2,
    h: 1.2,
    fill: { color: 'E74C3C' },
    rectRadius: 0.2
});

slide5.addText('运行测试\n预期失败', {
    fontSize: 14,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 7,
    y: 2.5,
    w: 2,
    h: 1.2,
    fill: { color: 'F39C12' },
    rectRadius: 0.2
});

slide5.addText('编写代码\nAI辅助实现', {
    fontSize: 14,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 4,
    y: 4,
    w: 2,
    h: 1.2,
    fill: { color: '27AE60' },
    rectRadius: 0.2
});

slide5.addText('重构优化\nAI建议', {
    fontSize: 14,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 1,
    y: 2.5,
    w: 2,
    h: 1.2,
    fill: { color: '9B59B6' },
    rectRadius: 0.2
});

// Footer
slide5.addText('测试驱动开发，AI让每个循环都高效', {
    fontSize: 14,
    color: '7F8C8D',
    italic: true,
    align: 'center',
    x: 0.5,
    y: 5.5,
    w: 9,
    h: 0.5
});

// Slide 6: Team Collaboration
let slide6 = pptx.addSlide();
slide6.background = { color: '667eea' };
slide6.addText('团队协作新范式', {
    fontSize: 28,
    color: 'FFFFFF',
    bold: true,
    align: 'center',
    x: 0,
    y: 0.5,
    w: '100%',
    h: 1
});

// 3x2 grid of team members
const teamMembers = [
    { icon: '开发者', role: '专注创造' },
    { icon: 'AI助手', role: '处理重复' },
    { icon: '架构师', role: '设计决策' },
    { icon: '测试工程师', role: '质量保证' },
    { icon: '知识库', role: '智能文档' },
    { icon: 'CI/CD', role: '自动化' }
];

teamMembers.forEach((member, index) => {
    const x = 0.5 + (index % 3) * 3;
    const y = 1.5 + Math.floor(index / 3) * 2;

    slide6.addText(member.icon, {
        fontSize: 32,
        color: 'FFFFFF',
        align: 'center',
        x: x,
        y: y,
        w: 3,
        h: 0.8,
        fill: { color: 'FFFFFF', transparency: 20 },
        shape: pptx.shapes.OVAL,
        rectRadius: 0.5
    });

    slide6.addText(member.role, {
        fontSize: 14,
        color: 'FFFFFF',
        bold: true,
        align: 'center',
        x: x,
        y: y + 0.9,
        w: 3,
        h: 0.5
    });
});

// Save presentation
pptx.writeFile({ fileName: 'claude-code-best-practices-images.pptx' })
    .then(fileName => {
        console.log(`✅ Created presentation: ${fileName}`);
        console.log('\n📋 Presentation includes:');
        console.log('1. 分层上下文策略 (Context Management Strategy)');
        console.log('2. AI赋能的代码审查 (AI-powered Code Review)');
        console.log('3. Claude Code 效果数据 (Performance Metrics)');
        console.log('4. 架构演进：单体到微服务 (Architecture Migration)');
        console.log('5. TDD的AI加速器 (TDD AI Accelerator)');
        console.log('6. 团队协作新范式 (Team Collaboration)');
    })
    .catch(err => {
        console.error('❌ Error creating presentation:', err);
    });
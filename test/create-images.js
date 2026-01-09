const PptxGenJS = require("pptxgenjs");
const fs = require('fs');

// Create presentation
let pptx = new PptxGenJS();

// Slide 1: Context Management Strategy
pptx.defineSlideMaster({
    title: 'CONTEXT_SLIDE',
    background: { color: '667eea' },
    objects: [
        { image: { x: 0, y: 0, w: '100%', h: '100%', path: 'https://via.placeholder.com/720x405/667eea/ffffff?text=Context+Management' } }
    ]
});

let slide1 = pptx.addSlide();
slide1.addText(
    [
        { text: '分层上下文策略', options: { fontSize: 36, color: 'FFFFFF', bold: true, align: 'center' } },
        { text: '', options: { breakLine: true } },
        { text: '项目层：架构概览、依赖关系', options: { fontSize: 18, color: 'FFFFFF', align: 'center', breakLine: true } },
        { text: '模块层：服务边界、API契约', options: { fontSize: 18, color: 'FFFFFF', align: 'center', breakLine: true } },
        { text: '任务层：当前焦点、重构范围', options: { fontSize: 18, color: 'FFFFFF', align: 'center', breakLine: true } }
    ],
    { x: 0, y: 1, w: '100%', h: '80%', align: 'center', valign: 'middle' }
);

// Slide 2: Before/After Comparison
let slide2 = pptx.addSlide();
slide2.addText(
    { text: 'AI赋能的代码审查', options: { fontSize: 32, color: '2C3E50', bold: true, align: 'center' } },
    { x: 0, y: 0.5, w: '100%', h: 1, align: 'center' }
);

// Before section
slide2.addText(
    { text: '传统审查 ❌', options: { fontSize: 24, color: 'C0392B', bold: true } },
    { x: 0.5, y: 1.5, w: 3, h: 0.5 }
);
slide2.addText([
    { text: '平均时间: 2小时', options: { fontSize: 14 } },
    { text: '发现Bug: 60%', options: { fontSize: 14 } },
    { text: '格式问题: 反复修改', options: { fontSize: 14 } },
    { text: '团队满意度: ⭐⭐', options: { fontSize: 14 } }
], { x: 0.5, y: 2, w: 3, h: 2, fill: 'FEE', color: '333' });

// Arrow
slide2.addText(
    { text: '→', options: { fontSize: 48, color: '3498DB' } },
    { x: 3.5, y: 2.5, w: 1, h: 1, align: 'center' }
);

// After section
slide2.addText(
    { text: 'AI辅助审查 ✅', options: { fontSize: 24, color: '27AE60', bold: true } },
    { x: 5, y: 1.5, w: 3, h: 0.5 }
);
slide2.addText([
    { text: '平均时间: 30分钟', options: { fontSize: 14 } },
    { text: '发现Bug: 90%', options: { fontSize: 14 } },
    { text: '格式问题: 自动修复', options: { fontSize: 14 } },
    { text: '团队满意度: ⭐⭐⭐⭐⭐', options: { fontSize: 14 } }
], { x: 5, y: 2, w: 3, h: 2, fill: 'EFE', color: '333' });

// Slide 3: Performance Metrics
let slide3 = pptx.addSlide();
slide3.background = { color: '2C3E50' };
slide3.addText(
    { text: 'Claude Code 效果数据', options: { fontSize: 32, color: 'FFFFFF', bold: true, align: 'center' } },
    { x: 0, y: 0.5, w: '100%', h: 1, align: 'center' }
);

// Create metrics grid
const metrics = [
    { number: '10h', label1: '每周节省时间', label2: '用于学习新技术' },
    { number: '60%', label1: '代码审查时间减少', label2: '专注架构讨论' },
    { number: '3天', label1: '微服务重构时间', label2: '原计划2周' },
    { number: '300%', label1: '系统吞吐量提升', label2: '性能优化成果' }
];

metrics.forEach((metric, index) => {
    const x = 0.5 + (index % 2) * 3.5;
    const y = 1.5 + Math.floor(index / 2) * 2.5;

    slide3.addShape(pptx.shapes.RECTANGLE, {
        x: x,
        y: y,
        w: 3,
        h: 2,
        fill: { color: '34495E', transparency: 50 }
    });

    slide3.addText(
        { text: metric.number, options: { fontSize: 48, color: '3498DB', bold: true, align: 'center' } },
        { x: x, y: y + 0.2, w: 3, h: 0.8, align: 'center' }
    );

    slide3.addText(
        { text: metric.label1, options: { fontSize: 14, color: 'FFFFFF', align: 'center' } },
        { x: x, y: y + 1, w: 3, h: 0.4, align: 'center' }
    );

    slide3.addText(
        { text: metric.label2, options: { fontSize: 14, color: 'CCCCCC', align: 'center' } },
        { x: x, y: y + 1.4, w: 3, h: 0.4, align: 'center' }
    );
});

// Slide 4: Architecture Migration
let slide4 = pptx.addSlide();
slide4.background = { color: 'F8F9FA' };
slide4.addText(
    { text: '架构演进：单体到微服务', options: { fontSize: 28, color: '2C3E50', bold: true, align: 'center' } },
    { x: 0, y: 0.5, w: '100%', h: 1, align: 'center' }
);

// Monolith box
slide4.addShape(pptx.shapes.RECTANGLE, {
    x: 0.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'FEE' },
    line: { color: 'E74C3C', width: 3 }
});
slide4.addText(
    { text: '单体应用\\n所有功能耦合', options: { fontSize: 16, color: 'C0392B', bold: true, align: 'center' } },
    { x: 0.5, y: 2.3, w: 2, h: 1, align: 'center', valign: 'middle' }
);

// Arrow
slide4.addText(
    { text: '→', options: { fontSize: 36, color: '3498DB' } },
    { x: 2.8, y: 2.5, w: 0.5, h: 0.5, align: 'center' }
);

// Strangler box
slide4.addShape(pptx.shapes.RECTANGLE, {
    x: 3.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'FFEEAA' },
    line: { color: 'F39C12', width: 3 }
});
slide4.addText(
    { text: '绞杀模式\\n逐步替换', options: { fontSize: 16, color: 'D68910', bold: true, align: 'center' } },
    { x: 3.5, y: 2.3, w: 2, h: 1, align: 'center', valign: 'middle' }
);

// Arrow
slide4.addText(
    { text: '→', options: { fontSize: 36, color: '3498DB' } },
    { x: 5.8, y: 2.5, w: 0.5, h: 0.5, align: 'center' }
);

// Microservices box
slide4.addShape(pptx.shapes.RECTANGLE, {
    x: 6.5,
    y: 2,
    w: 2,
    h: 1.5,
    fill: { color: 'EFE' },
    line: { color: '27AE60', width: 3 }
});
slide4.addText(
    { text: '微服务架构\\n服务解耦', options: { fontSize: 16, color: '229954', bold: true, align: 'center' } },
    { x: 6.5, y: 2.3, w: 2, h: 1, align: 'center', valign: 'middle' }
);

// Phase label
slide4.addText(
    { text: '识别边界 → 提取服务 → 数据迁移 → 完全解耦', options: { fontSize: 14, color: '7F8C8D', italic: true } },
    { x: 0.5, y: 4, w: 8, h: 0.5, align: 'center' }
);

// Slide 5: TDD Workflow
let slide5 = pptx.addSlide();
slide5.background = { color: 'ECF0F1' };
slide5.addText(
    { text: 'TDD的AI加速器', options: { fontSize: 28, color: '2C3E50', bold: true, align: 'center' } },
    { x: 0, y: 0.5, w: '100%', h: 1, align: 'center' }
);

// TDD Cycle - Center circle
slide5.addShape(pptx.shapes.OVAL, {
    x: 3,
    y: 2,
    w: 1.5,
    h: 1.5,
    fill: { color: '2C3E50' }
});
slide5.addText(
    { text: '快速\\n迭代', options: { fontSize: 16, color: 'FFFFFF', bold: true, align: 'center' } },
    { x: 3, y: 2.3, w: 1.5, h: 1, align: 'center', valign: 'middle' }
);

// TDD Steps
const tddSteps = [
    { text: '编写测试\\nAI生成', color: 'E74C3C', x: 3.2, y: 0.8 },
    { text: '运行测试\\n预期失败', color: 'F39C12', x: 5.5, y: 2 },
    { text: '编写代码\\nAI辅助实现', color: '27AE60', x: 3.2, y: 3.5 },
    { text: '重构优化\\nAI建议', color: '9B59B6', x: 0.8, y: 2 }
];

tddSteps.forEach(step => {
    slide5.addShape(pptx.shapes.RECTANGLE, {
        x: step.x,
        y: step.y,
        w: 1.5,
        h: 1,
        fill: { color: step.color },
        rectRadius: 0.1
    });
    slide5.addText(
        { text: step.text, options: { fontSize: 14, color: 'FFFFFF', bold: true, align: 'center' } },
        { x: step.x, y: step.y + 0.2, w: 1.5, h: 0.8, align: 'center', valign: 'middle' }
    });
});

// Footer text
slide5.addText(
    { text: '测试驱动开发，AI让每个循环都高效', options: { fontSize: 14, color: '7F8C8D', italic: true } },
    { x: 0, y: 4.5, w: 10, h: 0.5, align: 'center' }
);

// Slide 6: Team Collaboration
let slide6 = pptx.addSlide();
slide6.background = { color: '667eea' };
slide6.addText(
    { text: '团队协作新范式', options: { fontSize: 28, color: 'FFFFFF', bold: true, align: 'center' } },
    { x: 0, y: 0.5, w: '100%', h: 1, align: 'center' }
);

// Team members grid
const teamMembers = [
    { icon: '👨‍💻', role: '开发者', desc: '专注创造' },
    { icon: '🤖', role: 'AI助手', desc: '处理重复' },
    { icon: '👨‍💼', role: '架构师', desc: '设计决策' },
    { icon: '👩‍🔬', role: '测试工程师', desc: '质量保证' },
    { icon: '📚', role: '知识库', desc: '智能文档' },
    { icon: '🔄', role: 'CI/CD', desc: '自动化' }
];

teamMembers.forEach((member, index) => {
    const x = 1 + (index % 3) * 2.5;
    const y = 1.5 + Math.floor(index / 3) * 1.8;

    // Background box
    slide6.addShape(pptx.shapes.RECTANGLE, {
        x: x,
        y: y,
        w: 2,
        h: 1.5,
        fill: { color: 'FFFFFF', transparency: 80 },
        rectRadius: 0.1
    });

    // Icon circle
    slide6.addShape(pptx.shapes.OVAL, {
        x: x + 0.5,
        y: y + 0.2,
        w: 1,
        h: 1,
        fill: { color: 'FFFFFF', transparency: 50 }
    });

    // Icon text
    slide6.addText(
        { text: member.icon, options: { fontSize: 32, align: 'center' } },
        { x: x + 0.5, y: y + 0.3, w: 1, h: 0.8, align: 'center', valign: 'middle' }
    );

    // Role
    slide6.addText(
        { text: member.role, options: { fontSize: 14, color: 'FFFFFF', bold: true, align: 'center' } },
        { x: x, y: y + 0.9, w: 2, h: 0.3, align: 'center' }
    );

    // Description
    slide6.addText(
        { text: member.desc, options: { fontSize: 12, color: 'CCCCCC', align: 'center' } },
        { x: x, y: y + 1.15, w: 2, h: 0.3, align: 'center' }
    );
});

// Save presentation
pptx.writeFile({ fileName: 'claude-code-best-practices-images.pptx' }).then(fileName => {
    console.log(`Created file: ${fileName}`);
});
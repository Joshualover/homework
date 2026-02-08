#!/usr/bin/env python3
"""
设计系统文档自动生成脚本
支持创建完整的设计系统、组件库和组件设计文档
"""

import argparse
import os
from datetime import datetime


class DesignSystemGenerator:
    """设计系统生成器"""

    def __init__(self, project_name="Web应用", designer="UI设计师", theme="默认主题"):
        self.project_name = project_name
        self.designer = designer
        self.theme = theme
        self.current_date = datetime.now().strftime("%Y-%m-%d")

    def generate_design_tokens(self):
        """生成设计令牌（CSS变量）文档"""
        return f"""
# 设计系统文档：{self.project_name}

**文档版本**：v1.0
**创建日期**：{self.current_date}
**设计师**：{self.designer}\
**主题风格**：{self.theme}

---

## 一、颜色系统（Design Tokens）

### 1.1 主色系统
```css
:root {{
  /* 主色 */
  --color-primary-500: #1890ff;  /* 主品牌色 */
  --color-primary-600: #096dd9;  /* 悬停状态 */
  --color-primary-700: #0050b3;  /* 激活状态 */
  --color-primary-100: #e6f7ff;  /* 最浅背景 */

  /* 功能色 */
  --color-success: #52c41a;      /* 成功色 */
  --color-warning: #faad14;      /* 警告色 */
  --color-error: #ff4d4f;        /* 错误色 */
  --color-info: #1890ff;         /* 信息色 */

  /* 中性色 */
  --color-neutral-50: #fafafa;   /* 页面背景 */
  --color-white: #ffffff;        /* 卡片背景 */
  --color-neutral-900: #262626;  /* 标题文字 */
  --color-neutral-700: #595959;  /* 正文文字 */
  --color-neutral-500: #8c8c8c;  /* 辅助文字 */
  --color-neutral-300: #d9d9d9;  /* 边框颜色 */
}}
```

**颜色应用规范**
- 页面背景：var(--color-neutral-50)
- 卡片背景：var(--color-white)
- 主按钮：var(--color-primary-500)
- 主按钮悬停：var(--color-primary-600)
- 标题文字：var(--color-neutral-900)
- 正文文字：var(--color-neutral-700)

### 1.2 字体系统
```css
:root {{\
  /* 字体族 */
  --font-family-standard: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;

  /* 字体大小 */
  --font-size-h1: 32px;      /* 页面主标题 */
  --font-size-h2: 24px;      /* 模块标题 */
  --font-size-h3: 20px;      /* 卡片标题 */
  --font-size-lg: 16px;      /* 正文大号 */
  --font-size-md: 14px;      /* 正文默认 */
  --font-size-sm: 13px;      /* 辅助文字 */
  --font-size-xs: 12px;      /* 标签文字 */

  /* 字重 */
  --font-weight-normal: 400;
  --font-weight-medium: 500;  /* 常规强调 */
  --font-weight-semibold: 600; /* 标题 */
  --font-weight-bold: 700;    /* 重要信息 */

  /* 行高 */
  --line-height-tight: 1.25;   /* 标题 */
  --line-height-normal: 1.5;   /* 正文 */
  --line-height-relaxed: 1.75; /* 宽松 */
}}
```

**字体应用规范**
- 页面标题（H1）：32px，字重600
- 区域标题（H2）：24px，字重600
- 卡片标题（H3）：20px，字重500
- 正文内容：14px，行高1.5

### 1.3 间距系统
```css
:root {{
  /* 基于8点栅格系统 */
  --space-1: 4px;    /* 最小间距 */
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;   /* 组件内间距 */
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;   /* 组件间间距 */
  --space-10: 40px;
  --space-12: 48px;  /* 区块间距 */
  --space-16: 64px;
}}
```

**间距应用规范**
- 组件内小元素间距：8px
- 表单字段间距：16px
- 按钮组间距：8px
- 卡片内区块间距：16px 或 24px
- 页面区块间距：48px

### 1.4 圆角与阴影
```css
:root {{
  /* 圆角 */
  --radius-sm: 2px;   /* 小圆角 */
  --radius-md: 4px;   /* 常规圆角 */
  --radius-lg: 8px;   /* 卡片圆角 */
  --radius-xl: 12px;  /* 模态框圆角 */

  /* 阴影 */
  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}}
```

---

## 二、响应式断点

```css
:root {{
  /* 断点 */
  --breakpoint-sm: 768px;   /* 移动端和小平板 */
  --breakpoint-md: 1024px;  /* 平板和小笔记本 */
  --breakpoint-lg: 1280px;  /* 笔记本电脑 */
  --breakpoint-xl: 1440px;  /* 桌面显示器 */
}}
```

**响应式策略**
- **桌面端（≥1280px）**：多列布局，显示完整功能
- **平板端（768-1024px）**：两列布局，调整间距
- **移动端（<768px）**：单列布局，垂直堆叠

---

## 三、设计系统使用说明

### 3.1 在前端项目中使用

1. **创建设计令牌文件**
```bash
# 保存为项目文件名
design-tokens.css
```

2. **在项目中引入**
```html
<head>
  <link rel="stylesheet" href="./design-tokens.css">
<head>
```

3. **在组件中使用**
```css
.button {{
  background-color: var(--color-primary-500);
  padding: var(--space-3) var(--space-5);
  border-radius: var(--radius-md);
  font-size: var(--font-size-md);
}}.
```

### 3.2 在设计工具中使用

**Figma/Sketch设置**
1. 创建颜色样式：导入所有颜色变量
2. 创建文本样式：定义H1-H6、正文、辅助文字
3. 创建阴影样式：添加shadow-sm/lg/xl
4. 创建间距模板：使用Auto Layout（Figma）

### 3.3 维护与更新

**新增颜色**
1. 在CSS变量中定义
2. 说明使用场景
3. 在设计工具中同步
4. 通知开发团队更新

**修改变量**
1. 更新`:root`中的值
2. 测试所有使用该变量的组件
3. 更新设计工具
4. 提交Git记录变更

---

*本设计系统文档由UI/UX设计师技能自动生成 - {self.current_date}*
"""

    def generate_component_doc(self, component_name):
        """生成组件设计文档"""
        return f"""---
name: component_spec
---

# 组件设计文档：{component_name}

**组件版本**：v1.0
**创建日期**：{self.current_date}
**设计师**：{self.designer}
**关联设计系统**：{self.project_name}

---

## 1. 组件概述

### 1.1 组件名称
{component_name}

### 1.2 组件描述
[请在此处填写组件的功能用途和典型使用场景]

### 1.3 使用场景
- [场景1]
- [场景2]
- [场景3]

---

## 2. 视觉设计

### 2.1 尺寸规范
**默认尺寸**：宽[]×高[]

**尺寸变体**：
| 变体 | 宽度 | 高度 | 文字大小 | 使用场景 | 使用频率 |
|------|------|------|----------|----------|----------|
| 小 | []px | []px | []px | [场景] | 高频/中频/低频 |
| 中（默认） | []px | []px | []px | [场景] | 高频/中频/低频 |
| 大 | []px | []px | []px | [场景] | 高频/中频/低频 |

### 2.2 颜色系统
```css
/* 示例：使用设计系统变量 */
.{component_name.lower()} {{
  background-color: var(--color-primary-500);
  color: var(--color-white);
  border-color: var(--color-neutral-300);
}}
```

**颜色变体**：
| 状态/变体 | 背景色 | 文字色 | 边框色 | 提示 |
|-----------|--------|--------|--------|------|
| 默认 | [] | [] | [] | 适用场景 |
| 主要 | [] | [] | [] | 适用场景 |
| 次要 | [] | [] | [] | 适用场景 |
| 悬停 | [] | [] | [] | 状态变化 |
| 禁用 | [] | [] | [] | 状态变化 |
| 加载 | [] | [] | [] | 状态变化 |
| 错误 | [] | [] | [] | 状态变化 |
| 成功 | [] | [] | [] | 状态变化 |

### 2.3 字体规范
**字体信息**：
- 字体族：var(--font-family-standard)
- 字号：var(--font-size-md)
- 字重：var(--font-weight-medium)
- 行高：var(--line-height-normal)

### 2.4 间距与圆角
**内边距**：上[]px 右[]px 下[]px 左[]px

**外边距**：根据父级容器确定

**圆角**：var(--radius-md)

---

## 3. 组件状态

### 3.1 状态列表
| 状态 | 视觉表现 | 交互约束 | 适用场景 | 使用评率 |
|------|----------|----------|----------|----------|
| 默认 | [描述] | 可交互 | 初始状态 | 高频 |
| 悬停 | [描述] | 可交互 | 鼠标进入 | 高频 |
| 聚焦 | [描述] | 可交互 | Tab导航 | 中频 |
| 激活 | [描述] | 可交互 | 鼠标按下 | 中频 |
| 禁用 | [描述] | 禁止交互 | 条件不满足 | 低频 |
| 加载 | [描述] | 禁止交互 | 异步操作 | 低频 |
| 错误 | [描述] | 提示修复 | 验证失败 | 低频 |
| 成功 | [描述] | 短暂反馈 | 操作成功 | 低频 |

### 3.2 状态切换规则
```
默认 → 悬停：鼠标进入组件区域
悬停 → 激活：鼠标按下
激活 → 默认：鼠标松开
默认 → 聚焦：Tab键导航
聚焦 → 激活：Enter/Space键
任何状态 → 禁用：设置disabled属性
```

---

## 4. 交互行为

### 4.1 触发方式
- **鼠标**：悬停、点击、双击、拖拽
- **键盘**：Tab、Enter、Space、方向键、ESC
- **触摸**：轻触、长按、滑动

### 4.2 响应时间
- 悬停反馈：≤ 200ms
- 点击反馈：≤ 200ms

### 4.3 反馈机制
- 视觉反馈：[视觉变化描述]
- 动效反馈：[动画描述，如有]

---

## 5. 可访问性

### 5.1 ARIA标签
```html
<!-- 示例 -->
<{component_name.lower()} aria-label="[说明]" aria-describedby="[id]" role="[角色]">
```

### 5.2 键盘导航
- **Tab键**：可聚焦
- **Enter/Space键**：激活操作
- **ESC键**：关闭/取消（如适用）

### 5.3 焦点可见性
确保焦点清晰可见：
```css
:focus {{
  outline: 2px solid var(--color-primary-500);
  outline-offset: 2px;
}}
```

---

## 6. 实现指导

### 6.1 HTML结构
```html
<!-- 基础结构 -->
<div class="{component_name.lower()}">
  <!-- 组件内容 -->
</div>
```

### 6.2 CSS实现
```css
/* 基础样式 */
.{component_name.lower()} {{
  padding: var(--space-4);
  border-radius: var(--radius-md);
}}

/* 悬停状态 */
.{component_name.lower()}:hover {{
  /* 悬停样式 */
}}

/* 禁用状态 */
.{component_name.lower()}:disabled {{
  opacity: 0.5;
  cursor: not-allowed;
}}

/* 尺寸变体 */
.{component_name.lower()}--sm {{
  font-size: var(--font-size-sm);
  padding: var(--space-3);
}}

.{component_name.lower()}--lg {{
  font-size: var(--font-size-lg);
  padding: var(--space-6);
}}
```

### 6.3 JavaScript交互
```javascript
// 交互逻辑示例
const {component_name.lower()} = document.querySelector('.{component_name.lower()}');

{component_name.lower()}.addEventListener('click', function() {{
  // 事件处理
}});
```

### 6.4 使用示例
```html
<!-- 默认使用 -->
<{component_name.lower()} class="{component_name.lower()}">默认状态</{component_name.lower()}>

<!-- 主要变体 -->
<{component_name.lower()} class="{component_name.lower()} {component_name.lower()}--primary">主要</{component_name.lower()}>

<!-- 禁用状态 -->
<{component_name.lower()} class="{component_name.lower()}" disabled>禁用状态</{component_name.lower()}>
```

---

## 7. 注意事项

### 7.1 技术要点
- [ ] 必须设置的属性或参数
- [ ] 可选的配置项
- [ ] 默认值说明
- [ ] 开发时需要特别注意的点

### 7.2 使用建议
- [场景1说明]
- [场景2说明]

### 7.3 限制条件
- [已知限制]
- [兼容性说明]

---

**文档结束**

*本组件设计文档由UI/UX设计师技能自动生成 - {self.current_date}*
"""

    def generate_all(self, output_dir):
        """生成所有文档"""
        print(f"=" * 50)
        print(f"开始生成设计系统文档...")
        print(f"项目名称：{self.project_name}")
        print(f"设计师：{self.designer}")
        print(f="=" * 50)

        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)

        # 生成设计系统文档
        design_system_content = self.generate_design_tokens()

        # 文件名
        project_file_safe = self.project_name.replace(' ', '_').lower() if self.project_name else 'web_app'
        design_tokens_file = os.path.join(output_dir, f"design_system_{project_file_safe}.css")

        with open(design_tokens_file, 'w', encoding='utf-8') as f:
            f.write(design_system_content)

        print(f"✅ 设计系统文档已生成：{design_tokens_file}")

        # 生成组件模板文件
        component_template_file = os.path.join(output_dir, f"component_template.md")
        with open(component_template_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_component_doc("组件名称"))
        print(f"✅ 组件模板文档已生成：{component_template_file}")

        print("=" * 50)
        print("✨ 文档生成完成！")
        print("\n下一步：")
        print("1. 根据实际需求修改和完善文档内容")
        print("2. 补充具体的视觉设计细节")
        print("3. 定义组件状态和交互规则")
        print("4. 提供HTML/CSS代码示例")
        print("5. 与前端团队对齐实现方案")
        print("6. 组织设计评审会，收集反馈")

        return design_tokens_file, component_template_file


def main():
    parser = argparse.ArgumentParser(description='生成设计系统文档')
    parser.add_argument('--project', type=str, default='Web应用', help='项目名称')
    parser.add_argument('--designer', type=str, default='UI设计师', help='设计师姓名')
    parser.add_argument('--theme', type=str, default='默认主题', help='主题风格')
    parser.add_argument('--output', type=str, default='./', help='输出目录')

    args = parser.parse_args()

    # 创建生成器
    generator = DesignSystemGenerator(
        project_name=args.project,
        designer=args.designer,
        theme=args.theme
    )

    # 确保输出目录存在
    os.makedirs(args.output, exist_ok=True)

    # 生成文档
    generator.generate_all(args.output)


if __name__ == '__main__':
    main()

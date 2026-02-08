# 设计系统构建规范

## 一、设计系统定义

设计系统是产品设计和开发的基础，包含可重复使用的设计决策、组件、模式和标准。它确保产品在不同页面和功能中保持一致的用户体验。

## 二、设计令牌（Design Tokens）

### 2.1 颜色系统

```css
/* 主色系统 */
:root {
  --color-primary-50: #f0f9ff;
  --color-primary-100: #e0f2fe;
  --color-primary-200: #bae6fd;
  --color-primary-300: #7dd3fc;
  --color-primary-400: #38bdf8;
  --color-primary-500: #0ea5e9;  /* 主品牌色 */
  --color-primary-600: #0284c7;
  --color-primary-700: #0369a1;
  --color-primary-800: #075985;
  --color-primary-900: #0c4a6e;

  /* 功能色系统 */
  --color-success: #10b981;      /* 成功 */
  --color-warning: #f59e0b;      /* 警告 */
  --color-error: #ef4444;        /* 错误 */
  --color-info: #3b82f6;         /* 信息 */

  /* 中性色系统 */
  --color-neutral-50: #f9fafb;
  --color-neutral-100: #f3f4f6;
  --color-neutral-200: #e5e7eb;
  --color-neutral-300: #d1d5db;
  --color-neutral-400: #9ca3af;
  --color-neutral-500: #6b7280;  /* 默认文字色 */
  --color-neutral-600: #4b5563;
  --color-neutral-700: #374151;
  --color-neutral-800: #1f2937;  /* 标题文字色 */
  --color-neutral-900: #111827;
}
```

**颜色应用规范**
- 页面背景：使用 --color-neutral-50 或纯白色
- 卡片背景：使用白色，边框使用 --color-neutral-200
- 主要文字：标题使用 --color-neutral-800，正文使用 --color-neutral-700，辅助文字使用 --color-neutral-500
- 链接文字：默认使用 --color-primary-600，悬停使用 --color-primary-700

### 2.2 字体系统

```css
:root {
  /* 字体族 */
  --font-family-standard: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif;
  --font-family-mono: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, Courier, monospace;

  /* 字体大小 - 标题 */
  --font-size-h1: 32px;
  --font-size-h2: 24px;
  --font-size-h3: 20px;
  --font-size-h4: 18px;
  --font-size-h5: 16px;
  --font-size-h6: 14px;

  /* 字体大小 - 正文 */
  --font-size-xl: 18px;   /* 大字体 */
  --font-size-lg: 16px;   /* 常规字体 */
  --font-size-md: 14px;   /* 小字体（默认） */
  --font-size-sm: 13px;   /* 辅助文字 */
  --font-size-xs: 12px;   /* 标签文字 */

  /* 字重 */
  --font-weight-light: 300;
  --font-weight-normal: 400;
  --font-weight-medium: 500;  /* 常规强调 */
  --font-weight-semibold: 600; /* 标题 */
  --font-weight-bold: 700;    /* 重要信息 */

  /* 行高 */
  --line-height-tight: 1.25;  /* 标题 */
  --line-height-snug: 1.375;  /* 简介 */
  --line-height-normal: 1.5;  /* 正文 */
  --line-height-relaxed: 1.625; /* 宽松 */
}
```

**字体应用规范**
- 页面标题（H1）：32px（桌面）/ 24px（移动端），字重 600
- 区域标题（H2）：24px（桌面）/ 20px（移动端），字重 600
- 卡片标题（H3）：20px（桌面）/ 18px（移动端），字重 500
- 正文内容：14px（默认），行高 1.5
- 表格数据：14px，等宽字体（如需对齐）

### 2.3 间距系统

```css
:root {
  /* 基于8点栅格系统 */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;   /* 组件内小间距 */
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;   /* 组件间间距 */
  --space-10: 40px;
  --space-12: 48px;  /* 区块间距 */
  --space-16: 64px;
  --space-20: 80px;  /* 页面区块间距 */
}
```

**间距应用规范**
- 组件内小元素间距：8px
- 表单字段间距：16px
- 按钮组间距：8px
- 卡片内区块间距：16px 或 24px
- 页面区块间距：48px
- 卡片外边距：16px（移动端）/ 24px（桌面端）

### 2.4 圆角与阴影

```css
:root {
  /* 圆角 */
  --radius-sm: 2px;   /* 较小圆角 */
  --radius-md: 4px;   /* 常规圆角 */
  --radius-lg: 8px;   /* 卡片圆角 */
  --radius-xl: 12px;  /* 模态框圆角 */

  /* 阴影 */
  --shadow-xs: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-sm: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}
```

## 三、响应式设计

### 3.1 断点定义

```css
:root {
  /* 断点 */
  --breakpoint-sm: 768px;   /* 移动端和小平板 */
  --breakpoint-md: 1024px;  /* 平板和小笔记本 */
  --breakpoint-lg: 1280px;  /* 笔记本电脑 */
  --breakpoint-xl: 1440px;  /* 桌面显示器 */
  --breakpoint-2xl: 1920px; /* 大屏幕 */
}
```

### 3.2 响应式策略

**桌面优先（默认）→ 移动端适配**
- 默认设计桌面端（≥1280px）
- 平板端（768-1024px）：调整布局为两列，增大点击区域
- 移动端（<768px）：单列布局，垂直堆叠，简化交互

**隐藏与显示策略**
- 移动端隐藏次要功能，保留核心路径
- 移动端使用汉堡菜单代替水平导航
- 移动端优先显示主要内容，侧边栏转为手风琴或底部栏

## 四、设计令牌最佳实践

### 4.1 命名规范
- 使用语义化命名，而非视觉描述
- 正确：`--color-primary-500`，错误：`--color-blue-500`
- 正确：`--space-4`（16px），错误：`--space-16px`

### 4.2 维护策略
- 使用CSS变量时，在`:root`中统一定义
- 为每个令牌提供使用说明和应用场景
- 避免过度定义，只包含项目中实际使用的值
- 更新令牌后检查整个应用的一致性

### 4.3 与开发的协作
- 提供完整的`design-tokens.css`文件
- 创建JSON格式的令牌文件，供自动化工具使用
- 在前端框架中定义对应的CSS变量或主题配置
- 使用设计工具（Figma/Sketch）的令牌插件，保持设计与开发同步

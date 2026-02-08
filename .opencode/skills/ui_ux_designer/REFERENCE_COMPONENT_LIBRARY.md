# 组件库设计规范

## 一、组件设计原则

### 1.1 组件分类

**基础组件（Atoms）**
- 按钮、输入框、复选框、单选框、开关、下拉框
- 标签、徽章、头像、图标

**复合组件（Molecules）**
- 表单字段组、搜索框+按钮、卡片头部
- 分页器、面包屑、标签页

**业务组件（Organisms）**
- 完整表格、复杂表单、数据卡片、模态框
- 侧边栏、导航菜单、表格工具栏

### 1.2 组件设计目标
- **一致性**：相同类型的组件在不同场景下有统一的外观和行为
- **可配置性**：通过属性配置支持多种变体和尺寸
- **可扩展性**：易于扩展新功能，不破坏现有实现
- **无障碍性**：遵循ARIA规范，支持键盘导航和屏幕阅读器

## 二、基础组件设计规范

### 2.1 按钮（Button）

**设计规范**
```css
.button {
  padding: 8px 20px;        /* 默认内边距 */
  font-size: 14px;          /* 文字大小 */
  font-weight: 500;         /* 字重 */
  border-radius: 4px;       /* 圆角 */
  line-height: 1.5;         /* 行高 */
  cursor: pointer;
  border: 1px solid transparent;
  transition: all 0.2s ease;
}
```

**组件状态**
- **默认**：正常显示，可点击
- **悬停**：背景色加深10%，轻微阴影
- **激活**：背景色加深20%，阴影增强
- **禁用**：背景色变灰，透明度50%，cursor: not-allowed
- **加载**：显示加载动画，禁止点击

**尺寸变体**
| 尺寸 | 高度 | 内边距 | 文字大小 | 使用场景 |
|------|------|--------|----------|----------|
| 小 | 28px | 6px 16px | 13px | 紧凑型界面内 |
| 中（默认） | 36px | 8px 20px | 14px | 通用场景 |
| 大 | 44px | 12px 24px | 16px | 主操作按钮 |

**类型变体**
- **主要按钮**：实心填充，使用主品牌色
- **次要按钮**：描边样式，透明背景
- **文字按钮**：无背景无描边，仅文字+图标
- **危险按钮**：红色背景，用于删除等危险操作
- **幽灵按钮**：深色背景上的浅色文字按钮

**使用示例**
```html
<button class="button button--primary">保存设置</button>
<button class="button button--secondary">取消</button>
<button class="button button--text">查看详情</button>
<button class="button button--primary" disabled>提交中...</button>
```

### 2.2 输入框（Input）

**设计规范**
```css
.input {
  height: 36px;                /* 默认高度 */
  padding: 0 12px;             /* 内边距 */
  font-size: 14px;             /* 文字大小 */
  border: 1px solid var(--color-neutral-300);
  border-radius: 4px;          /* 圆角 */
  background-color: white;
  transition: border-color 0.2s;
}

.input:focus {
  outline: none;
  border-color: var(--color-primary-500);
  box-shadow: 0 0 0 2px rgba(14, 165, 233, 0.2);
}
```

**组件状态**
- **默认**：正常边框颜色
- **聚焦**：主色边框+光晕效果
- **禁用**：灰色背景，不可编辑
- **错误**：红色边框+错误提示
- **成功**：绿色边框（可选）

**变体类型**
- **基础输入框**：单行文本输入
- **文本域**：多行文本输入（最小3行）
- **搜索框**：带搜索图标+清除按钮
- **密码框**：带显示/隐藏切换
- **数字框**：带加减按钮

**尺寸规范**
| 尺寸 | 高度 | 文字大小 | 使用场景 |
|------|------|----------|----------|
| 小 | 28px | 13px | 紧凑表单 |
| 中（默认） | 36px | 14px | 通用场景 |
| 大 | 44px | 16px | 重要表单 |

**表单字段完整结构**
```html
<div class="form-field">
  <label class="form-field__label">邮箱地址</label>
  <div class="form-field__control">
    <input type="email" class="input" placeholder="请输入邮箱地址">
  </div>
  <div class="form-field__helper">我们将发送验证邮件到您的邮箱</div>
  <div class="form-field__error">请输入正确的邮箱格式</div>
</div>
```

### 2.3 开关（Switch）

**设计规范**
```css
.switch {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 20px;
}

.switch__input {
  opacity: 0;
  width: 0;
  height: 0;
}

.switch__slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: var(--color-neutral-300);
  transition: 0.3s;
  border-radius: 34px;
}

.switch__slider:before {
  position: absolute;
  content: "";
  height: 14px;
  width: 14px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  transition: 0.3s;
  border-radius: 50%;
}

.switch__input:checked + .switch__slider {
  background-color: var(--color-primary-500);
}

.switch__input:checked + .switch__slider:before {
  transform: translateX(24px);
}
```

**组件状态**
- **关闭**：灰色背景，旋钮在左侧
- **开启**：主色背景，旋钮在右侧
- **禁用**：透明度降低，不可交互

**使用示例**
```html
<label class="switch">
  <input type="checkbox" class="switch__input">
  <span class="switch__slider"></span>
</label>
```

### 2.4 选择器（Selector）

**下拉选择器（Dropdown/Select）**
- 单击触发下拉菜单
- 鼠标悬停高亮选项
- 选中后关闭下拉，显示选中值
- 支持搜索（大数据集时）
- 支持多选（带复选框）
- 键盘支持：Enter展开，方向键导航，Enter/Escape确认/取消

**单选按钮（Radio）**
- 圆形外观
- 选中状态显示圆点
- 同一组选项互斥
- 悬停显示高亮
- 点击区域：包含文字标签

**复选框（Checkbox）**
- 方形外观
- 选中状态显示对勾
- 支持多选
- 支持半选中状态（子选项部分选中）
- 点击区域：包含文字标签

## 三、复合组件设计规范

### 3.1 表格（Table）

**设计规范**
```css
.table {
  width: 100%;
  border-collapse: collapse;
}

.table th {
  padding: 12px;
  text-align: left;
  font-weight: 600;
  border-bottom: 2px solid var(--color-neutral-200);
  font-size: 14px;
  color: var(--color-neutral-700);
}

.table td {
  padding: 12px;
  border-bottom: 1px solid var(--color-neutral-200);
  font-size: 14px;
}

.table tr:hover {
  background-color: var(--color-neutral-50);
}

.table--striped tr:nth-child(even) {
  background-color: var(--color-neutral-50);
}
```

**表格状态**
- **空状态**：显示空数据插画+提示文字
- **加载中**：显示骨架屏或加载动画
- **排序**：表头支持点击排序，显示排序图标
- **筛选**：支持列筛选

**交互功能**
- 行选择：单选或多选（带复选框）
- 行操作：悬停显示操作按钮（编辑/删除）
- 可展开：点击展开行内详情
- 可编辑：双击单元格编辑内容

### 3.2 卡片（Card）

**设计规范**
```css
.card {
  background-color: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  overflow: hidden;  /* 确保圆角作用于内部元素 */
}

.card__header {
  padding: var(--space-5);
  border-bottom: 1px solid var(--color-neutral-100);
}

.card__body {
  padding: var(--space-5);
}

.card__footer {
  padding: var(--space-5);
  border-top: 1px solid var(--color-neutral-100);
}
```

**卡片变体**
- **基础卡片**：仅内容和边框
- **阴影卡片**：提升视觉层次
- **图片卡片**：顶部包含图片（高度200px）
- **可点击卡片**：悬停阴影加深，cursor: pointer
- **横向卡片**：图片+内容横向布局

### 3.3 模态框（Modal）

**设计规范**
- 居中显示，z-index: 1000+
- 半透明黑色背景遮罩
- 宽度自适应，最大宽度600px
- 圆角12px (var(--radius-xl))
- 动画：fade-in 200ms + scale 200ms

**结构**
```css
.modal {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background-color: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-xl);
  z-index: 1000;
  max-width: 600px;
  width: 90vw;
  max-height: 90vh;
  overflow-y: auto;
}

.modal__header {
  padding: var(--space-6);
  border-bottom: 1px solid var(--color-neutral-100);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal__close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: var(--color-neutral-400);
}

.modal__close:hover {
  color: var(--color-neutral-700);
}

.modal__body {
  padding: var(--space-6);
}

.modal__footer {
  padding: var(--space-6);
  border-top: 1px solid var(--color-neutral-100);
  display: flex;
  justify-content: flex-end;
  gap: var(--space-4);
}
```

**交互行为**
- 点击遮罩或关闭按钮关闭
- 支持ESC键关闭
- 表单模态框：底部放置确认/取消按钮
- 信息模态框：底部仅放置关闭按钮
- 锁屏：模态框打开时，背景不可滚动

### 3.4 标签页（Tabs）

**设计规范**
```css
.tabs__nav {
  display: flex;
  border-bottom: 1px solid var(--color-neutral-200);
}

.tab {
  padding: var(--space-4) var(--space-6);
  cursor: pointer;
  border-bottom: 2px solid transparent;
  margin-bottom: -1px;
  font-size: 14px;
  color: var(--color-neutral-600);
  transition: all 0.2s;
}

.tab:hover {
  color: var(--color-neutral-800);
}

.tab--active {
  color: var(--color-primary-600);
  border-bottom-color: var(--color-primary-500);
  font-weight: 500;
}

.tabs__panels {
  padding-top: var(--space-6);
}

.tabs__panel {
  display: none;
}

.tabs__panel--active {
  display: block;
}
```

**交互行为**
- 点击标签切换面板内容
- 支持键盘导航：方向键切换
- 支持滚动导航：标签过多时横向滚动

## 四、组件状态管理

### 4.1 所有组件通用状态

| 状态 | 视觉表现 | 交互约束 | 适用场景 |
|------|----------|----------|----------|
| **默认** | 标准样式 | 可点击/可交互 | 初始状态 |
| **悬停** | 背景加深/阴影加深 | 可点击 | 鼠标悬停 |
| **聚焦** | 描边高亮/光晕 | 键盘导航 | Tab键选中 |
| **激活** | 颜色加深/阴影增强 | 可点击 | 鼠标按下 |
| **禁用** | 透明度50%，灰色调 | 禁止交互 | 条件不满足 |
| **加载** | 显示加载动画/骨架 | 禁止交互 | 异步操作 |
| **错误** | 红色边框/红色文字 | 提示修复 | 验证失败 |
| **成功** | 绿色边框/对勾图标 | 短暂反馈 | 操作成功 |

### 4.2 状态切换规则
- **默认 → 悬停**：鼠标进入组件区域
- **悬停 → 激活**：鼠标按下
- **激活 → 默认**：鼠标松开
- **默认 → 聚焦**：Tab键导航
- **聚焦 → 激活**：Enter/Space键
- **任何状态 → 禁用**：通过属性控制
- **默认 → 加载**：异步操作开始
- **加载 → 默认/成功/错误**：异步操作完成

### 4.3 状态保持时间
- 悬停状态：鼠标停留期间保持
- 激活状态：鼠标按下~200ms
- 聚焦状态：Tab键离开或点击其他区域
- 加载状态：异步操作完成时结束（通常<3秒）
- 成功/错误状态：3-5秒后自动消失

## 五、组件可访问性

### 5.1 ARIA标签
```html
<!-- 按钮 -->
<button aria-label="关闭">✕</button>

<!-- 输入框 -->
<label for="email">邮箱地址</label>
<input id="email" type="email" aria-describedby="email-help">
<div id="email-help">我们将发送验证邮件到您的邮箱</div>

<!-- 模态框 -->
<div role="dialog" aria-labelledby="modal-title" aria-modal="true">
  <h2 id="modal-title">确认删除</h2>
</div>

<!-- 开关 -->
<label class="switch">
  <input type="checkbox" role="switch" aria-checked="true">
  <span class="switch__slider"></span>
</label>
```

### 5.2 键盘导航
- **Tab**：按顺序导航可交互元素
- **Enter/Space**：激活按钮、链接、开关
- **方向键**：在单选按钮组、选项卡、下拉菜单间导航
- **Escape**：关闭模态框、下拉菜单

### 5.3 焦点可见性
- 确保键盘导航时焦点清晰可见
- 使用`outline: 2px solid var(--color-primary-500)`样式
- 避免移除默认焦点样式而未提供替代方案

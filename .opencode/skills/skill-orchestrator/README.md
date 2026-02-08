# Skill Orchestrator

一个智能的skill编排器，帮助你管理和使用Claude Code中的所有skills。

## 功能

### 1. Skill索引管理
自动扫描并解析所有skills，生成结构化索引：
- 按功能域分类（产品、开发、代码质量、工作流等）
- 提取每个skill的描述、触发关键词、核心能力
- 支持动态更新，新增skill自动纳入索引

### 2. 智能技能匹配
根据你的任务描述，推荐最相关的skills：
- 关键词匹配
- 功能域匹配
- 阶段匹配

### 3. 工作流编排
分析任务需求，生成skill执行计划：
- 识别skill之间的依赖关系
- 确定执行顺序（顺序/并行/条件分支）
- 生成可视化工作流图

### 4. 自动搜索安装缺失Skills（新增）
当检测到任务所需skill不存在时：
- 使用search-skill从可信市场搜索
- 询问用户确认后自动安装到本地
- 安装完成后重新扫描更新索引
- 继续生成完整的工作流计划

## 使用方法

### 查询所有可用skills

```
你：我有哪些skills可用？
→ 生成完整的skills索引文档
```

### 获取特定功能的skills

```
你：有哪些与前端开发相关的skills？
→ 列出frontend_engineer, react-best-practices, web-design-guidelines等
```

### 规划任务工作流

```
你：我想创建一个博客网站，需要怎么做？
→ 分析任务 → 匹配skills → 生成工作流计划

阶段1：需求分析 → product_manager_expert
阶段2：UI设计 → ui_ux_designer
阶段3：前端开发 → frontend_engineer
```

### 代码质量提升

```
你：帮我审查并优化这段React代码
→ 生成工作流计划

阶段1：代码审查 → code-reviewer
阶段2：最佳实践检查 → react-best-practices
阶段3：验证 → verification-before-completion
```

### 自动搜索并安装缺失Skills（新增）

```
你：我想开发一个AI Agent应用
→ 分析任务需求

发现缺失skills：
✗ agent-orchestrator（AI Agent架构设计）
✗ langchain-expert（LangChain框架专家）

→ 调用search-skill搜索"agent orchestration"
→ 找到：anthropics/skills/agent-orchestrator

询问：是否安装 agent-orchestrator？
你：是

→ 执行安装：
   git clone https://github.com/anthropics/skills.git temp_skills
   cp -r temp_skills/agent-orchestrator .claude/skills/
   rm -rf temp_skills

✓ 安装完成

→ 继续搜索并安装 langchain-expert
→ 生成完整工作流计划

阶段1：需求分析 → product_manager_expert
阶段2：Agent架构 → agent-orchestrator（新安装）
阶段3：LangChain实现 → langchain-expert（新安装）
阶段4：前端开发 → frontend_engineer
```

## 触发关键词

- "有哪些skill"
- "用什么skill完成"
- "skill工作流"
- "任务规划"
- "skill推荐"
- "编排skill"
- "如何完成这个任务"
- "需要哪些步骤"
- "搜索skill"
- "安装skill"

## 工作原理

```
用户任务 → 解析任务类型
           ↓
    匹配相关skills（基于关键词、功能域）
           ↓
    检测skill缺口
           ↓
    如有缺失 → 调用search-skill搜索
           ↓
    用户确认 → 安装skills到本地
           ↓
    重新扫描更新索引
           ↓
    分析依赖关系
           ↓
    生成执行计划
           ↓
    用户确认后执行（或仅规划）
```

## 编排模式

| 模式 | 描述 | 示例 |
|------|------|------|
| 顺序执行 | A的输出是B的输入 | PRD → 设计 → 开发 |
| 并行执行 | 多个skill独立运行 | 同时运行多个测试 |
| 条件分支 | 根据条件选择路径 | 有PRD vs 无PRD |

## 常见工作流

### 完整项目开发
```
product_manager_expert → ui_ux_designer → frontend_engineer
```

### 代码审查流程
```
code-reviewer → requesting-code-review → verification-before-completion
```

### 研究与规划
```
deep-research → planning-with-files → executing-plans
```

## 注意事项

- 此skill仅生成工作流计划，不会自动执行其他skills
- 每次运行时会动态更新skill索引
- 安装新skill前会询问用户确认
- 如果找不到相关skill，会明确告知并提供替代建议
- 安装的skills来自可信市场（anthropics/skills等）

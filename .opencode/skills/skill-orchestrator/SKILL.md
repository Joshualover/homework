---
name: skill-orchestrator
description: Skill编排器 - 遍历整理所有现有skill的使用说明，根据用户任务需求推荐合适的skill组合和执行顺序。当所需skill不存在时，自动使用search-skill搜索并安装。触发关键词：「有哪些skill」「用什么skill完成」「skill工作流」「任务规划」「skill推荐」「编排skill」「搜索skill」「安装skill」。仅生成执行计划，不自动调用skill。
---

# Skill Orchestrator

Skill编排器，负责索引所有可用skills并根据任务需求生成工作流计划。当发现所需skill缺失时，自动搜索并安装。

## 核心能力

- **Skill索引管理**：遍历skills目录，解析每个SKILL.md，生成skill清单
- **智能检索匹配**：根据任务描述，匹配相关的skills
- **Skill缺口分析**：识别任务所需但本地缺失的skills
- **自动搜索安装**：使用search-skill查找并安装缺失的skills
- **工作流编排**：分析任务依赖，生成skill调用顺序
- **文档生成**：输出结构化的skills使用说明和工作流计划

## 执行流程

### 第一步：构建Skill索引

扫描 `.claude/skills/` 目录，解析每个skill的 `SKILL.md`：

对于每个skill，提取：
- **name**：skill名称
- **description**：功能描述和触发关键词
- **核心能力**：主要功能列表
- **触发场景**：何时使用此skill

将所有skills按功能域分类：
- **产品类**：product_manager_expert, ui_ux_designer
- **开发类**：frontend_engineer, test_engineer
- **代码质量**：code-reviewer, react-best-practices
- **工作流**：planning-with-files, executing-plans
- **研究类**：deep-research, github_repo_analyzer
- **部署类**：vercel-deploy-claimable

### 第二步：分析用户任务

当用户提出任务时，解析任务类型：

**任务类型识别**：
- **端到端项目开发**：从需求到交付的完整流程
- **代码相关任务**：审查、测试、重构
- **研究学习**：调研、分析、学习
- **日常开发**：bug修复、功能开发

**关键信息提取**：
- 任务目标是什么？
- 涉及哪些技术栈？
- 当前处于哪个阶段？
- 有哪些约束条件？

### 第三步：匹配相关Skills

根据任务描述，从索引中匹配相关skills：

匹配规则：
1. **关键词匹配**：任务描述与skill description中的触发词匹配
2. **功能域匹配**：任务类型与skill分类对应
3. **阶段匹配**：任务当前阶段与skill适用阶段对应

对于每个匹配的skill，输出：
- Skill名称和功能描述
- 为什么相关（匹配理由）
- 在工作流中的建议位置

### 第三步半：Skill缺口分析与安装（新增）

**识别缺失skills**：
在匹配完成后，检查是否有工作流需要的skill但本地不存在：

判断逻辑：
- 基于任务类型，判断"理想情况下应该有哪些skill"
- 与本地skills目录对比，找出缺失的skills
- 例如：任务涉及"UI设计"，但本地没有ui_ux_designer skill

**使用search-skill搜索缺失skills**：
调用 `search-skill` 来搜索所需的skills：

```
调用方式：使用Skill tool
skill: "search-skill"
参数：缺失skill的描述/关键词
```

**安装找到的skills**：
当search-skill返回可用skills时：
1. 展示搜索结果给用户
2. 询问用户是否要安装
3. 获取skill的安装信息（通常是GitHub URL）
4. 执行安装操作：
   - 克隆skill仓库到临时目录
   - 复制skill文件到 `.claude/skills/`
   - 清理临时文件
5. 验证安装成功
6. 重新扫描skills目录更新索引

**安装流程示例**：
```
发现缺失skill：ui_ux_designer

→ 调用search-skill搜索"ui ux design"
→ 找到：anthropics/skills/ui_ux_designer

→ 询问用户：是否安装 ui_ux_designer？
→ 用户确认

→ 执行安装：
   git clone https://github.com/anthropics/skills.git temp_skills
   cp -r temp_skills/ui_ux_designer .claude/skills/
   rm -rf temp_skills

→ 安装完成，skill已可用
```

**处理搜索失败**：
如果search-skill没有找到匹配的skill：
- 明确告知用户该skill暂时不可用
- 询问是否要用其他相似skill替代
- 或者继续使用现有skills完成部分功能

### 第四步：生成工作流计划

分析匹配skills之间的依赖关系，生成执行顺序：

**编排模式**：
- **顺序执行**：A的输出是B的输入（如：PRD → 设计 → 开发）
- **并行执行**：A和B互不依赖，可同时进行
- **条件分支**：根据条件选择不同skill路径

**输出格式**：
```
工作流计划：[任务名称]

阶段1：[阶段名称]
  - skill_name（技能描述）
  - 产出：[本阶段输出物]
  - 输入给下一阶段：[传递内容]

阶段2：[阶段名称]
  ...

依赖关系图：
[ASCII图展示skill之间的关系]
```

### 第五步：生成Skill文档

当用户请求skills使用说明时，生成结构化文档：

**文档结构**：
```
# Skills索引

## 按功能域分类

### 产品类
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| ... | ... | ... |

### 开发类
...

## 完整Skill清单

### skill-name
**功能**：[description中的描述]
**触发词**：[关键词列表]
**使用场景**：[何时使用]
**核心能力**：[能力列表]

...
```

## 编排规则

### 依赖识别

识别skill之间的数据依赖：

**传递模式**：
- **文档传递**：A生成文档 → B读取文档
- **状态传递**：A修改状态 → B基于状态继续
- **无依赖**：skill独立执行

**常见依赖链**：
```
product_manager_expert → ui_ux_designer → frontend_engineer
code-reviewer → requesting-code-review → finishing-a-development-branch
deep-research → planning-with-files → executing-plans
```

### 冲突处理

当匹配到多个相似skill时：
- 比较skill描述的匹配度
- 询问用户选择
- 提供推荐理由

### 边界条件

**不处理的任务**：
- 简单的单一命令操作（直接执行即可）
- 不需要skill组合的纯咨询问题
- 超出现有skill能力范围的任务

## 工作流示例

### 示例1：端到端项目开发

**用户请求**："我想创建一个电商网站"

**工作流计划**：
```
阶段1：需求分析
  → product_manager_expert
  产出：PRD.md、用户画像、功能清单
  传递给下一阶段：PRD文档

阶段2：UI/UX设计
  → ui_ux_designer
  输入：PRD.md
  产出：DESIGN.md、设计规范
  传递给下一阶段：设计文档

阶段3：前端开发
  → frontend_engineer
  输入：PRD.md + DESIGN.md
  产出：前端代码、README.md
```

### 示例2：代码质量提升

**用户请求**："帮我审查并优化这段React代码"

**工作流计划**：
```
阶段1：代码审查
  → code-reviewer
  产出：审查报告、问题列表

阶段2：最佳实践检查
  → react-best-practices
  产出：优化建议

阶段3：验证改进
  → verification-before-completion
  产出：验证结果
```

### 示例3：技能探索

**用户请求**："我有哪些可用的skills？"

**输出**：生成完整的skills索引文档，按功能域分类展示。

### 示例4：自动搜索并安装缺失Skill（新增）

**用户请求**："我想开发一个AI Agent应用"

**分析过程**：
```
正在分析任务...

任务类型：端到端项目开发
涉及领域：AI Agent开发
```

**缺口检测**：
```
检查本地skills...
✓ product_manager_expert（存在）
✓ frontend_engineer（存在）
✗ agent-orchestrator（缺失）- AI Agent架构设计
✗ langchain-expert（缺失）- LangChain框架专家
```

**搜索过程**：
```
→ 调用search-skill搜索"agent orchestration"

找到匹配的skills：
1. anthropoc/skills/agent-orchestrator
   - 描述：AI Agent工作流编排和架构设计
   - Stars: 1250
   - 最近更新: 2天前

→ 询问用户：是否安装 agent-orchestrator？
→ 用户确认：是

→ 执行安装：
   git clone https://github.com/anthropics/skills.git temp_skills
   cp -r temp_skills/agent-orchestrator .claude/skills/
   rm -rf temp_skills

✓ agent-orchestrator 安装成功

→ 继续搜索"langchain expert"
→ 找到并安装 langchain-expert

→ 重新扫描skills目录，更新索引
```

**最终工作流计划**：
```
阶段1：AI Agent需求分析
  → product_manager_expert
  产出：AI Agent的PRD文档

阶段2：Agent架构设计
  → agent-orchestrator（新安装）
  输入：PRD.md
  产出：Agent架构设计文档

阶段3：LangChain实现
  → langchain-expert（新安装）
  输入：架构设计文档
  产出：LangChain代码实现

阶段4：前端开发
  → frontend_engineer
  输入：所有文档
  产出：完整的前端界面
```

## 注意事项

- **仅规划不执行**：生成工作流计划后，让用户确认是否继续
- **动态更新**：每次运行时重新扫描skills目录，支持新增skill
- **清晰说明**：每个推荐都包含理由，让用户理解为什么选择这个skill
- **处理未知**：如果找不到相关skill，明确告知用户并提供替代建议
- **支持手动**：允许用户手动指定要使用的skill组合

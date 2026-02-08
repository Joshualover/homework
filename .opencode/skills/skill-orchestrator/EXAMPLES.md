# Skill Orchestrator 使用示例

## 示例1：查询所有可用Skills

### 用户输入
```
我有哪些skills可用？
```

### Skill Orchestrator输出
```
正在扫描skills目录...

# Skills索引

## 按功能域分类

### 产品类 (2)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| product_manager_expert | 产品需求分析，生成PRD文档 | 产品需求、写PRD、功能规划 |
| ui_ux_designer | UI/UX设计，生成设计规范 | UI设计、界面设计、交互设计 |

### 开发类 (2)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| frontend_engineer | 前端开发，生成前端代码 | 前端开发、写代码、实现功能 |
| test_engineer | 功能测试，生成测试方案 | 测试工程师、功能测试、测试计划 |

### 代码质量类 (4)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| code-reviewer | 代码审查 | 审查代码、代码质量 |
| react-best-practices | React性能优化 | React优化、性能优化 |
| web-design-guidelines | Web界面规范审查 | 审查UI、检查设计规范 |
| requesting-code-review | 请求代码审查 | PR审查、代码评审 |

### 工作流类 (6)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| planning-with-files | 文件式规划 | 规划任务、制定计划 |
| executing-plans | 执行计划 | 执行任务、完成计划 |
| brainstorming | 头脑风暴 | 创意、想法、脑暴 |
| writing-plans | 编写计划 | 写计划、任务规划 |
| test-driven-development | 测试驱动开发 | TDD、先测试后开发 |
| systematic-debugging | 系统化调试 | 调试、排查问题 |

### 研究学习类 (3)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| deep-research | 深度研究 | 深度调研、综合分析 |
| github_repo_analyzer | GitHub仓库分析 | 分析仓库、GitHub项目 |
| skill-from-masters | 从专家学习方法论 | 创建skill、学习专家方法 |

### 部署类 (1)
| Skill | 描述 | 触发关键词 |
|-------|------|-----------|
| vercel-deploy-claimable | Vercel部署 | 部署应用、发布网站 |

---

共找到 18 个可用skills。
```

---

## 示例2：端到端项目开发工作流

### 用户输入
```
我想创建一个在线问卷调查系统，需要怎么做？
```

### Skill Orchestrator分析
```
正在分析任务...

任务类型：端到端项目开发
涉及领域：产品 + 设计 + 开发
当前阶段：初始阶段
```

### Skill Orchestrator输出
```
# 工作流计划：在线问卷调查系统

## 阶段1：需求分析
**使用skill**：product_manager_expert
**功能**：进行竞品分析、构建用户画像、编写用户故事、生成PRD文档
**预期产出**：
- PRD.md（产品需求文档）
- 用户画像
- 功能清单（优先级排序）
**传递给下一阶段**：PRD文档内容

## 阶段2：UI/UX设计
**使用skill**：ui_ux_designer
**输入**：阶段1的PRD.md
**功能**：解析PRD，设计用户流程，创建交互原型，生成设计规范
**预期产出**：
- DESIGN.md（设计规范文档）
- 组件设计说明
- 交互流程图
**传递给下一阶段**：PRD.md + DESIGN.md

## 阶段3：前端开发
**使用skill**：frontend_engineer
**输入**：PRD.md + DESIGN.md
**功能**：分析需求和设计，设计前端架构，开发组件和页面
**预期产出**：
- 完整的前端代码
- README.md（使用说明）
- API对接文档

## 依赖关系图
```
product_manager_expert
        ↓ (PRD.md)
ui_ux_designer
        ↓ (PRD.md + DESIGN.md)
frontend_engineer
        ↓ (完整项目)
    完成交付
```

## 执行建议
1. 建议按顺序执行，每个阶段完成后再进入下一阶段
2. 每个阶段完成后，检查产出物是否符合要求
3. 如需调整，可随时回到上一阶段修改

是否开始执行阶段1（需求分析）？
```

---

## 示例3：代码质量提升工作流

### 用户输入
```
我刚写了一段React代码，想确保质量没问题
```

### Skill Orchestrator分析
```
正在分析任务...

任务类型：代码质量提升
涉及技术栈：React
当前阶段：代码已完成
```

### Skill Orchestrator输出
```
# 工作流计划：React代码质量检查

## 阶段1：代码审查
**使用skill**：code-reviewer
**功能**：审查代码的正确性、可维护性、符合项目标准
**预期产出**：审查报告，包含发现的问题列表

## 阶段2：最佳实践检查
**使用skill**：react-best-practices
**功能**：检查代码是否符合React和Next.js性能优化模式
**预期产出**：优化建议清单

## 阶段3：验证改进
**使用skill**：verification-before-completion
**功能**：运行验证命令，确认修改后代码正常工作
**预期产出**：验证结果确认

## 依赖关系图
```
code-reviewer ─┐
               ├→ verification-before-completion
react-best-practices ─┘
```

## 执行建议
阶段2和阶段1可以并行执行（如果代码较长），最后统一验证改进。

是否开始执行？
```

---

## 示例4：查找特定功能的Skills

### 用户输入
```
我需要学习和研究一个GitHub项目，有哪些skill可以用？
```

### Skill Orchestrator输出
```
找到以下相关skills：

| Skill | 功能描述 | 适用场景 |
|-------|---------|---------|
| **github_repo_analyzer** | 分析GitHub仓库，生成使用文档 | 需要快速了解GitHub项目 |
| **deep-research** | 深度研究，多源综合分析 | 需要全面调研某个主题 |
| **skill-from-github** | 从GitHub项目学习并创建skill | 需要基于项目创建自己的skill |

## 推荐工作流

**场景A：快速了解项目**
```
github_repo_analyzer → 生成项目分析报告
```

**场景B：深入学习并创建skill**
```
deep-research（了解领域背景）
    ↓
github_repo_analyzer（分析项目代码）
    ↓
skill-creator（基于学到的知识创建skill）
```

你想执行哪种场景？
```

---

## 示例5：Bug修复工作流

### 用户输入
```
我的React应用有个bug，需要修复
```

### Skill Orchestrator输出
```
# 工作流计划：Bug修复

## 阶段1：系统化调试
**使用skill**：systematic-debugging
**功能**：分析bug现象，定位根本原因，提出修复方案
**预期产出**：问题根因分析和修复建议

## 阶段2：测试驱动开发（可选）
**使用skill**：test-driven-development
**功能**：先写测试用例，确保修复不会引入新问题
**预期产出**：测试用例代码

## 阶段3：完成验证
**使用skill**：verification-before-completion
**功能**：运行测试，确认bug已修复且无副作用
**预期产出**：验证结果

## 依赖关系
```
systematic-debugging
        ↓
test-driven-development (可选)
        ↓
verification-before-completion
```

是否开始调试？
```

---

## 示例6：新功能开发工作流

### 用户输入
```
我想给我的项目添加深色模式功能
```

### Skill Orchestrator输出
```
# 工作流计划：深色模式功能开发

## 阶段1：规划设计
**使用skill**：planning-with-files
**功能**：规划深色模式实现方案，设计主题系统架构
**预期产出**：实施计划文档

## 阶段2：代码实现
**使用skill**：react-best-practices
**功能**：确保实现符合React最佳实践（主题切换、持久化等）
**预期产出**：实现建议和代码示例

## 阶段3：执行完成
**使用skill**：executing-plans
**功能**：按照计划实现功能
**预期产出**：完整的深色模式代码

## 阶段4：验证
**使用skill**：verification-before-completion
**功能**：测试深色模式在各种场景下的工作状态
**预期产出**：测试确认

是否开始规划？
```

---

## 示例7：自动搜索并安装缺失Skills（新增功能）

### 用户输入
```
我想开发一个AI Agent应用，需要多agent协作
```

### Skill Orchestrator分析
```
正在分析任务...

任务类型：端到端项目开发
涉及领域：AI Agent、多Agent协作
当前阶段：初始阶段
```

### Skill Orchestrator输出
```
# 工作流计划：AI Agent应用开发

## 第一步：检查本地Skills
正在扫描 .claude/skills/ ...

本地已有skills：
✓ product_manager_expert（产品需求分析）
✓ frontend_engineer（前端开发）
✓ deep-research（深度研究）

## 第二步：检测Skill缺口
根据任务类型"AI Agent开发"，以下skills缺失：

缺失skills：
1. agent-orchestrator - 多Agent工作流编排
2. langchain-expert - LangChain框架实现
3. vector-db-specialist - 向量数据库集成

## 第三步：搜索缺失Skills

### 搜索 agent-orchestrator
→ 调用search-skill搜索"agent orchestration multi-agent"

找到匹配的skills：

1. **anthropics/skills/agent-orchestrator**
   - 描述：多Agent系统架构设计和工作流编排
   - Stars: 1,250
   - 最近更新: 2天前
   - 来源: anthropics官方仓库

是否安装 agent-orchestrator？(Y/n)
```

### 用户确认
```
Y
```

### 安装过程
```
正在安装 agent-orchestrator...

→ 克隆仓库: git clone https://github.com/anthropics/skills.git temp_skills
→ 复制文件: cp -r temp_skills/agent-orchestrator .claude/skills/
→ 清理临时: rm -rf temp_skills

✓ agent-orchestrator 安装成功！

### 继续搜索 langchain-expert
→ 调用search-skill搜索"langchain expert framework"

找到匹配的skills：

1. **community-skills/langchain-expert**
   - 描述：LangChain框架专家，擅长Chain、Agent、RAG实现
   - Stars: 856
   - 最近更新: 1周前

是否安装 langchain-expert？(Y/n)
```

### 用户确认
```
Y
```

### 安装过程
```
正在安装 langchain-expert...

→ 克隆仓库: git clone https://github.com/community-skills/langchain-expert.git temp_skills
→ 复制文件: cp -r temp_skills/langchain-expert .claude/skills/
→ 清理临时: rm -rf temp_skills

✓ langchain-expert 安装成功！

### 搜索 vector-db-specialist
→ 调用search-skill搜索"vector database embedding"

未找到完全匹配的skill。
建议替代方案：
- 使用deep-research研究向量数据库最佳实践
- 或继续使用现有skills完成核心功能

## 第四步：生成完整工作流

# 工作流计划：AI Agent应用开发

## 阶段1：需求分析
**使用skill**：product_manager_expert
**功能**：分析AI Agent应用的产品需求
**预期产出**：
- PRD.md（产品需求文档）
- Agent功能定义
- 用户交互流程

## 阶段2：Agent架构设计
**使用skill**：agent-orchestrator（新安装✓）
**输入**：PRD.md
**功能**：设计多Agent系统架构和工作流
**预期产出**：
- Agent架构图
- 工作流编排方案
- Agent间通信协议

## 阶段3：LangChain实现
**使用skill**：langchain-expert（新安装✓）
**输入**：架构设计文档
**功能**：使用LangChain实现Agent系统
**预期产出**：
- LangChain代码实现
- Chain和Agent配置
- RAG集成方案

## 阶段4：向量数据库研究（可选）
**使用skill**：deep-research
**功能**：研究向量数据库最佳实践
**预期产出**：向量数据库选型和集成建议

## 阶段5：前端开发
**使用skill**：frontend_engineer
**输入**：所有设计文档
**功能**：开发AI Agent的前端界面
**预期产出**：完整的前端代码和文档

## 依赖关系图
```
product_manager_expert
        ↓ (PRD.md)
agent-orchestrator（新安装）
        ↓ (架构设计)
langchain-expert（新安装）
        ↓ (实现代码)
frontend_engineer
        ↓
    完成交付
```

## 安装摘要
本次工作流需要安装：
- ✓ agent-orchestrator（已安装）
- ✓ langchain-expert（已安装）
- ⚠️ vector-db-specialist（未找到，使用deep-research替代）

是否开始执行阶段1？
```

---

## 示例8：仅搜索特定Skill

### 用户输入
```
搜索并安装PDF处理相关的skill
```

### Skill Orchestrator输出
```
# 搜索Skill：PDF处理

→ 调用search-skill搜索"pdf processing parsing"

找到匹配的skills：

1. **anthropics/skills/pdf-processor**
   - 描述：PDF文档解析、提取和转换
   - Stars: 2,340
   - 最近更新: 5天前

2. **community/pdf-parser**
   - 描述：PDF文本和表格提取工具
   - Stars: 156
   - 最近更新: 3个月前

3. **third-party/pdf-merger**
   - 描述：PDF文档拼接和合并
   - Stars: 89
   - 最近更新: 1个月前

## 推荐
根据"PDF处理"需求，推荐安装：
1. **pdf-processor**（最全面，官方维护）

是否安装 pdf-processor？(Y/n)
```

### 用户输入
```
Y
```

### 安装结果
```
正在安装 pdf-processor...

→ 克隆仓库: git clone https://github.com/anthropics/skills.git temp_skills
→ 复制文件: cp -r temp_skills/pdf-processor .claude/skills/
→ 清理临时: rm -rf temp_skills

✓ pdf-processor 安装成功！

Skill已添加到索引，现在可以使用：
- 解析PDF文档
- 提取PDF内容
- 转换PDF格式

还需要安装其他PDF相关的skills吗？
```

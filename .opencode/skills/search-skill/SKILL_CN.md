---
name: search-skill
description: 从可信市场搜索和推荐 Claude Code 技能
model: sonnet
---

# 搜索技能

根据用户需求从可信市场搜索和推荐 Claude Code Skills。

## 使用时机

当用户描述需求并希望找到现有的 Skill 来解决它时使用。

示例：
- "有没有可以自动生成变更日志的技能？"
- "帮我找一个前端设计相关的技能"
- "我需要一个可以自动化浏览器操作的技能"

## 数据源（按信任级别排序）

### 第一层级 - 官方/高信任度（优先展示）
| 来源 | URL | 说明 |
|--------|-----|-------|
| anthropics/skills | github.com/anthropics/skills | 官方示例，最可靠 |
| ComposioHQ/awesome-claude-skills | github.com/ComposioHQ/awesome-claude-skills | 精心挑选，12k+ stars |

### 第二层级 - 社区策划（次要）
| 来源 | URL | 说明 |
|--------|-----|-------|
| travisvn/awesome-claude-skills | github.com/travisvn/awesome-claude-skills | 社区策划，21k+ stars |
| skills.sh | skills.sh | Vercel 官方目录 |

### 第三层级 - 聚合器（谨慎使用）
| 来源 | URL | 说明 |
|--------|-----|-------|
| skillsmp.com | skillsmp.com | 自动抓取，需要额外筛选 |

## 搜索流程

### 步骤 1：解析用户意图

从用户描述中提取：
- 核心功能关键词（例如：changelog、browser、frontend）
- 使用场景（例如：development、testing、design）
- 特殊需求（例如：语言支持、特定框架）

### 步骤 2：多源搜索

**重要提示：仅搜索这 5 个来源。不要搜索整个互联网。**

按优先级搜索：

```
1. 首先搜索第一层级（官方/高信任度）
2. 如果结果少于 5 个，继续搜索第二层级
3. 如果仍然不足，使用严格筛选搜索第三层级
4. 如果仍然找不到，如实告知用户 - 不要扩展到其他来源
```

允许的搜索查询（使用 `site:` 限制范围）：
```
site:github.com/anthropics/skills {keywords}
site:github.com/ComposioHQ/awesome-claude-skills {keywords}
site:github.com/travisvn/awesome-claude-skills {keywords}
site:skills.sh {keywords}
site:skillsmp.com {keywords}
```

搜索方法：
- GitHub 仓库：使用 `site:github.com/{repo}` 限制搜索范围
- skills.sh：仅使用 WebFetch 从 skills.sh 抓取搜索结果
- skillsmp.com：使用 WebFetch 并进行额外验证

**不要：**
- 搜索整个网络
- 使用没有 `site:` 限制的宽泛查询
- 包含来自未知来源的结果

### 步骤 3：质量过滤（关键）

**必须过滤以下内容：**

| 过滤条件 | 原因 |
|------------------|--------|
| GitHub stars < 10 | 未经验证 |
| 最后更新 > 6 个月前 | 可能已弃用 |
| 无 SKILL.md 文件 | 非标准格式 |
| README 过于简陋 | 质量问题 |
| 包含可疑代码模式 | 安全风险 |

**安全检查：**
- 请求敏感权限（例如：~/.ssh、环境变量）
- 向未知域名的外部网络请求
- 包含 eval() 或动态代码执行
- 修改系统文件

### 步骤 4：结果排序

评分公式：
```
分数 = 来源权重 × 0.4 + Stars 权重 × 0.3 + 新近度权重 × 0.2 + 相关性 × 0.1

来源权重：
- 第一层级：1.0
- 第二层级：0.7
- 第三层级：0.4
```

### 步骤 5：格式化输出

返回前 5-10 个结果：

```markdown
## 找到 X 个相关技能

### 推荐使用
1. **[skill-name](github-url)** - 来源：anthropics/skills
   - 功能：xxx
   - Stars：xxx | 最后更新：xxx
   - 安装：`/plugin marketplace add xxx`

### 值得考虑
2. **[skill-name](github-url)** - 来源：ComposioHQ
   ...

### 不推荐（仅供参考）
- [skill-name](url) - 原因：低 stars / 未维护
```

## 示例

**用户**：有没有帮助编写提交消息的技能？

**搜索流程**：
1. 提取关键词：commit、message、git
2. 搜索第一层级：在 anthropics/skills 中找到 git-commit-assistant
3. 搜索第二层级：在 ComposioHQ 中找到 semantic-commit
4. 过滤：排除 stars < 10 的结果
5. 排序：官方来源优先

**输出**：
```
## 找到 3 个相关技能

### 推荐使用
1. **git-commit-assistant** - 来源：anthropics/skills（官方）
   - 功能：生成语义化提交消息
   - 安装：`/plugin marketplace add anthropics/claude-code`

2. **semantic-commit** - 来源：ComposioHQ
   - 功能：遵循 conventional commits 规范
   - Stars：890 | 最后更新：2 周前
```

## 重要说明

1. **绝不推荐未经验证的 Skills** - 宁可推荐少一点，也不要推荐有风险的
2. **对第三层级来源保持谨慎** - 来自 skillsmp.com 的结果必须双重检查
3. **如果找不到合适的** - 如实告知用户，建议使用 skill-from-masters 创建自己的技能
4. **安全顾虑** - 清楚地告知用户风险，让他们自己决定

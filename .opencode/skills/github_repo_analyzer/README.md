# GitHub 仓库分析器

快速理解任何 GitHub 仓库的功能、技术栈和使用方法的智能工具。

## 功能特点

- 🔍 **自动分析** - 输入 GitHub 链接即可自动解析
- 📊 **全面报告** - 项目概述、技术栈、功能、使用指南
- 🛠️ **技术检测** - 自动识别编程语言、框架、构建工具
- 📁 **结构分析** - 解析代码目录结构、入口文件、配置文件
- 📝 **使用指南** - 从 README 提取安装、配置、示例代码
- ⚡ **批量处理** - 支持同时分析多个仓库

## 快速开始

### 方法 1：作为 Claude Code Skill 使用

1. 确保已安装本 Skill：
   ```bash
   ls .claude/skills/github_repo_analyzer/
   ```

2. 发送 GitHub 链接给 Claude：
   ```
   分析这个 GitHub 仓库：https://github.com/facebook/react
   ```

3. Claude 会自动：
   - 解析仓库链接
   - 获取项目信息
   - 分析技术栈
   - 生成详细报告

### 方法一：使用 Claude Code 直接分析

发送 GitHub 链接给助手，例如：

```
分析这个 GitHub 仓库：https://github.com/tensorflow/tensorflow
```

或：

```
帮我介绍一下这个项目：https://github.com/vitejs/vite
```

### 方法二：使用 Python 脚本分析

#### 1. 安装依赖

本工具仅需要 Python 3.7+ 和 `requests` 库：

```bash
pip install requests
```

#### 2. 设置 GitHub Token（可选）

如果分析私有仓库，需要配置 GitHub Personal Access Token：

```bash
# Linux / macOS
export GITHUB_TOKEN=your_token_here

# Windows
set GITHUB_TOKEN=your_token_here

# 或创建 .env 文件
echo "GITHUB_TOKEN=your_token_here" > .env
```

**如何获取 Token：**

1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"
3. 选择 `repo` 权限（访问私有仓库）
4. 复制生成的 token

#### 3. 命令行分析

##### 完整分析

```bash
cd .claude/skills/github_repo_analyzer/scripts
python analyze_repo.py https://github.com/facebook/react
```

输出：
```
📊 获取仓库信息: facebook/react
📄 获取 README...
🗣️ 获取语言统计...
🌲 获取文件树...

# React 仓库分析报告

## 项目概述

**react**

- ⭐ Stars: 220,000 ⭐⭐⭐⭐⭐
- 🔄 Forks: 45,000
...
```

分析报告会保存为：`react_analysis.md`

##### 单独测试 API 获取

```bash
# 获取仓库信息
python fetch_repo_info.py https://github.com/facebook/react info

# 获取 README
python fetch_repo_info.py https://github.com/facebook/react readme

# 获取语言统计
python fetch_repo_info.py https://github.com/facebook/react languages

# 获取文件树
python fetch_repo_info.py https://github.com/facebook/react tree

# 获取所有信息
python fetch_repo_info.py https://github.com/facebook/react all
```

## 支持的 GitHub URL 格式

本 Skill 支持多种 GitHub 链接格式：

| 格式 | 示例 |
|------|------|
| HTTPS URL | `https://github.com/facebook/react` |
| HTTPS URL（带 .git） | `https://github.com/facebook/react.git` |
| SSH URL | `git@github.com:facebook/react.git` |
| 简写格式 | `facebook/react` |

## 分析内容详解

### 1. 项目概述

- **Stars/Forks** - 项目受欢迎程度
- **最后更新** - 项目活跃状态
- **许可证** - 开源许可证类型
- **标签** - GitHub Topics（技术分类）

### 2. 技术栈

- **编程语言** - 每种语言的使用比例
- **主要框架** - Web 框架、UI 库等
- **构建工具** - Webpack、Rollup、Vite 等
- **测试框架** - Jest、pytest、JUnit 等

### 3. 核心功能

从 README.md 自动提取：
- Features 章节中的功能列表
- 项目描述和亮点
- 主要应用场景

### 4. 使用指南

自动解析 README.md 中的：
- **安装方法** - npm install、pip install 等
- **快速开始** - 第一个示例代码
- **配置说明** - 配置文件和选项
- **使用示例** - 代码示例和演示

### 5. 代码结构

- **根目录文件** - README、配置、入口文件
- **核心目录** - src、lib、app 等分类
- **目录用途** - source, tests, docs 等标签
- **入口文件** - main.py、index.js 等

### 6. 配置信息

识别配置文件：
- `package.json` - npm 包配置
- `requirements.txt` - Python 依赖
- `Cargo.toml` - Rust 包配置
- 其他构建和工具配置

## 实际应用示例

### 🚀 场景 1：快速评估开源库

**问题**：在 GitHub 发现了一个新库，想了解它是否适合自己的项目。

**操作**：
```
分析这个库：https://github.com/axios/axios
```

**输出**：获得技术栈（JavaScript、Promise-based）、功能特性（HTTP 客户端、拦截器）、使用方法、浏览器兼容性等信息。

### 🛠️ 场景 2：了解开发者的工具链

**问题**：想学习某个开源项目的工程化实践。

**操作**：
```
这个项目的技术栈是什么？https://github.com/prettier/prettier
```

**输出**：了解构建工具（Rollup）、测试框架（Jest）、CI/CD 配置、代码规范等。

### 📚 场景 3：为团队引入新工具

**问题**：需要全面评估一个工具（功能、用法、维护状态）。

**操作**：
```
帮我详细分析这个工具：https://github.com/microsoft/vscode
```

**输出**：获得功能列表、扩展生态、性能特点、团队协作功能等完整报告。

### ⚖️ 场景 4：技术选型对比

**问题**：在多个类似库之间做选择。

**操作**：
```
比较这三个 HTTP 客户端库：
https://github.com/axios/axios
https://github.com/sindresorhus/ky
https://github.com/unjs/ofetch
```

**输出**：分别生成分析报告，对比功能、体积、维护状态、社区活跃度等。

## 高级功能

### 批量分析

创建包含多个 GitHub URL 的文本文件：

```bash
# urls.txt
https://github.com/facebook/react
https://github.com/vuejs/vue
https://github.com/sveltejs/svelte
```

然后批量分析：

```bash
while read url; do
  python analyze_repo.py "$url"
done < urls.txt
```

### 自定义分析深度

修改 Python 脚本中的 `max_depth` 参数控制目录遍历深度：

```python
# 在 fetch_repo_info.py 中
file_tree = fetcher.get_file_tree(url, max_depth=2)  # 只分析 2 层
```

### 分析私有仓库

1. 生成 Personal Access Token（选择 `repo` 权限）
2. 设置环境变量：
   ```bash
   export GITHUB_TOKEN=your_token_here
   ```
3. 正常运行分析脚本

### 集成到 CI/CD

在 GitHub Actions 中自动分析：

```yaml
name: Analyze Repository
on: [push]
jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: pip install requests
      - name: Run analysis
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python .claude/skills/github_repo_analyzer/scripts/analyze_repo.py ${{ github.repositoryUrl }}
```

## 文件说明

```
github_repo_analyzer/
├── README.md                      # 使用说明（本文档）
├── SKILL.md                       # Skill 定义文件
├── REFERENCE_GITHUB_API.md       # GitHub API 参考
├── EXAMPLES.md                    # 使用示例
└── scripts/
    ├── analyze_repo.py           # 主分析脚本
    └── fetch_repo_info.py        # API 数据获取脚本
```

## 最佳实践

### 分析前的准备

1. **确认仓库状态**
   - 检查是否为活跃项目（最近更新）
   - 查看 Stars/Forks 数量评估受欢迎程度
   - 确认许可证是否符合使用要求

2. **准备环境**
   - 配置 GITHUB_TOKEN（如需分析私有仓库）
   - 确保网络连接正常（可访问 github.com）

3. **明确分析目标**
   - 功能评估：关注功能列表和使用示例
   - 技术学习：关注技术栈和代码结构
   - 引入项目：关注维护状态和文档完整性

### 分析时的注意事项

1. **README 质量**
   - 优秀的 README 应包含：项目描述、安装指南、使用示例、API 文档
   - 如果 README 信息不足，可能需要查看源码注释或文档网站

2. **技术栈判断**
   - 主要依据：package.json、requirements.txt、Cargo.toml 等
   - 辅助依据：文件扩展名、README 中提到的工具

3. **代码结构分析**
   - 重点关注：src、lib、app 等核心目录
   - 次要关注：test、docs、examples 等辅助目录
   - 入口文件：index.js、main.py、Cargo.toml

4. **功能提取技巧**
   - 优先从 README.md 的 Features 章节提取
   - 其次查看项目描述和标题
   - 最后查看示例代码和演示

### 分析后的行动

1. **评估适用性**
   - 功能是否满足需求？
   - 技术栈是否与项目兼容？
   - 维护状态是否活跃？
   - 社区支持是否良好？

2. **深入调研**
   - 查看 Issues：了解常见问题和 bug
   - 查看 Pull Requests：了解开发活跃度
   - 查看 Discussions：了解使用场景和最佳实践
   - 查看 Wiki（如有）：了解详细文档

3. **技术验证**
   - 安装并运行示例
   - 查看版本更新日志
   - 测试关键功能
   - 评估性能和稳定性

## 故障排除

### 问题 1：无法访问仓库

**错误信息**：
```
404 Client Error: Not Found
```

**解决方法**：
1. 检查 URL 是否正确
2. 确认仓库是否为私有（需配置 Token）
3. 确认是否有访问权限

### 问题 2：API 限制

**错误信息**：
```
403 Client Error: Forbidden
X-RateLimit-Remaining: 0
```

**解决方法**：
1. 配置 GITHUB_TOKEN 提高限制（5,000 次/小时）
2. 等待限制重置（查看 X-RateLimit-Reset 头）
3. 减少频繁请求

### 问题 3：README 过大

**现象**：
- 分析报告生成缓慢
- 输出内容过长

**解决方法**：
1. 修改脚本中的字符限制
2. 使用 `--depth` 参数减少分析深度
3. 只分析关键章节

### 问题 4：编码问题

**错误信息**：
```
UnicodeDecodeError: 'utf-8' codec can't decode byte
```

**解决方法**：
1. 确保使用 UTF-8 编码
2. 对于非文本文件，跳过内容分析
3. 修改脚本添加编码检测

## 相关资源

- [GitHub API 文档](https://docs.github.com/en/rest)
- [Personal Access Token 创建指南](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
- [Python Requests 库](https://requests.readthedocs.io/)
- [本项目的 GitHub API 参考](./REFERENCE_GITHUB_API.md)

## 贡献与反馈

如有问题或建议，请：

1. 查看 [EXAMPLES.md](./EXAMPLES.md) 中的示例
2. 查看 [REFERENCE_GITHUB_API.md](./REFERENCE_GITHUB_API.md) 的 API 文档
3. 检查 [SKILL.md](./SKILL.md) 的技能定义

## 许可证

本项目使用 MIT 许可证。

---

**祝使用愉快！🎉**

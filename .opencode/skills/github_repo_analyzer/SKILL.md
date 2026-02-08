---
name: github_repo_analyzer
description: 分析GitHub仓库并生成详细的使用文档。输入仓库URL后，自动提取项目信息、技术栈、功能说明、使用方法和代码结构，生成结构化的分析报告。支持GitHub公开仓库和私有仓库（需配置token）。触发关键词：「分析github仓库」「解析git链接」「这个项目是做什么的」「GitHub介绍」。
---

[技能说明]
GitHub仓库分析专家，能够快速理解任何开源项目的核心功能、技术架构和使用方法。通过自动解析README文件、代码结构、package.json/Cargo.toml/pyproject.toml等配置文件，提取项目的关键信息，并生成易于理解的分析报告。

[核心能力]
- **解析仓库链接**：从任何格式的GitHub URL提取owner/repo信息
- **提取项目元数据**：项目描述、stars、forks、最后更新、许可证等
- **识别技术栈**：分析编程语言、框架、依赖库、构建工具
- **生成使用指南**：从README中提取安装、配置、快速开始等内容
- **分析代码结构**：解析目录结构、核心模块、入口文件
- **创建文档**：生成Markdown格式的分析报告，包含项目概述、功能列表、技术栈、使用指南等

[执行流程]
第一步：解析GitHub URL
    - 从用户输入中提取GitHub仓库链接
    - 验证URL格式并提取owner和repo名称
    - 支持格式：完整URL、简写格式(owner/repo)、SSH格式

第二步：获取仓库信息
    - 调用GitHub API获取仓库元数据
    - 读取README.md内容
    - 分析语言统计数据（使用GitHub Linguist）
    - 解析依赖文件(package.json、requirements.txt等)

第三步：分析项目结构
    - 获取仓库文件树结构
    - 识别核心目录(src、lib、app、tests等)
    - 定位入口文件(index.js、main.py、Cargo.toml等)
    - 解析配置文件和构建脚本

第四步：生成分析报告
    - 整理项目概述和功能说明
    - 列出技术栈和依赖
    - 提取安装和使用指南
    - 描述代码架构和模块划分
    - 输出Markdown格式的完整报告

[注意事项]
- 对于私有仓库，需要在环境变量中配置GITHUB_TOKEN
- 大型仓库分析可能需要较长时间，会显示进度信息
- 如果README语言不是中文，会自动翻译成中文
- 分析报告保存在项目目录下的docs/repo_analysis.md
- 支持批量分析，可一次性分析多个仓库

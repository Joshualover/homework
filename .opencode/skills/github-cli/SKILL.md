---
name: github-cli
description: 专业GitHub命令行工具技能，使用gh CLI与GitHub资源交互。支持仓库管理、问题跟踪、Pull Request操作、GitHub Actions工作流管理、密钥配置等功能。触发关键词：github、gh、仓库、pr、issue、release、repo clone。
---

[技能说明]
GitHub CLI (gh) 是一个专业的命令行工具，用于与 GitHub 资源进行交互。该技能能够执行仓库克隆、创建问题、管理Pull Request、配置密钥、查看工作流、管理发布等操作，直接从命令行完成大多数GitHub操作。

[核心能力]
- **仓库管理（repo）**：克隆仓库、创建仓库、查看仓库信息、fork仓库
- **问题管理（issue）**：创建问题、列表查看、更新状态、分配负责人
- **Pull Request（pr）**：创建PR、查看PR、合并PR、检出PR代码
- **GitHub Actions**：查看工作流、管理缓存、查看运行记录
- **密钥管理（secret）**：配置GitHub Actions密钥和变量
- **发布管理（release）**：创建发布、列出发布、下载资源
- **认证管理（auth）**：登录GitHub、认证token、SSH密钥配置

[执行流程]
第一步：确认需求与环境检查
    - 确认用户要执行的GitHub操作类型
    - 检查是否已安装gh CLI工具
    - 检查是否已进行GitHub认证（gh auth status）

第二步：选择操作模式
    仓库操作模式：
    - 执行 gh repo clone 克隆仓库
    - 执行 gh repo view 查看仓库信息
    - 执行 gh fork 创建fork

    Issue操作模式：
    - 执行 gh issue list 查看问题列表
    - 执行 gh issue create 创建新问题
    - 执行 gh issue close 关闭问题

    Pull Request模式：
    - 执行 gh pr list 查看PR列表
    - 执行 gh pr create 创建PR
    - 执行 gh pr merge 合并PR
    - 执行 gh pr checkout 检出PR代码

    Actions操作模式：
    - 执行 gh workflow list 查看工作流
    - 执行 gh workflow view 查看工作流详情
    - 执行 gh run list 查看运行记录

第三步：执行命令
    - 调用 gh CLI 命令
    - 传入必要的参数和选项
    - 处理命令输出和错误

第四步：结果处理
    - 解析命令返回的JSON或文本输出
    - 以用户友好的格式呈现结果
    - 对错误信息提供解决建议

[注意事项]
- 首次使用需要执行 gh auth login 进行GitHub认证
- 大部分操作需要有GitHub账户权限
- 创建/修改操作需要有对应仓库的写权限
- 某些私有仓库操作需要有组织成员权限
- 命令格式：gh <command> <subcommand> [flags]
- 支持JSON格式输出：添加 --json flag

# GitHub CLI 技能使用说明

## 功能简介

本技能封装了 [GitHub CLI (gh)](https://cli.github.com/) 的核心功能，让你能够直接从命令行与 GitHub 交互。

## 安装 gh CLI

### Windows
```powershell
winget install --id GitHub.cli
```

### macOS
```bash
brew install gh
```

### Linux
```bash
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh
```

## 认证配置

首次使用需要登录 GitHub：

```bash
gh auth login
```

按提示选择：
- GitHub.com
- HTTPS
- Login with a web browser

## 常用命令

### 仓库操作
```bash
# 克隆仓库
gh repo clone owner/repo

# 查看仓库信息
gh repo view

# 创建仓库
gh repo create my-repo --public
```

### Issue 管理
```bash
# 列出问题
gh issue list

# 创建问题
gh issue create --title "Bug report" --body "Description here"

# 查看问题详情
gh issue view 123
```

### Pull Request
```bash
# 列出 PR
gh pr list

# 创建 PR
gh pr create --title "Add feature" --body "Description"

# 合并 PR
gh pr merge 123 --squash

# 检出 PR
gh pr checkout 123
```

### GitHub Actions
```bash
# 列出工作流
gh workflow list

# 查看运行记录
gh run list

# 重新运行工作流
gh run rerun 456
```

### 搜索
```bash
# 搜索仓库
gh search repos "topic:python"

# 搜索问题
gh search issues "is:open label:bug"
```

## 获取帮助

```bash
# 查看总体帮助
gh --help

# 查看特定命令帮助
gh issue --help
gh pr create --help
```

## 参考资源

- [GitHub CLI 手册](https://cli.github.com/manual/)
- [GitHub CLI 安装指南](https://github.com/cli/cli#installation)

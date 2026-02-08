# Homework 仓库

由 OpenClaw Agent 协助管理。

## 用途

- 作业文件存储与整理
- 学习笔记备份
- 代码/文档版本管理

## 目录结构

```
/
├── README.md
├── subjects/          # 按科目分类
│   ├── math/         # 数学
│   ├── english/      # 英语
│   └── programming/  # 编程
├── notes/            # 笔记
├── archive/          # 归档
└── .opencode/        # OpenCode 配置和技能
```

## 快捷命令

直接告诉我：
- "添加作业" — 创建新文件
- "整理文件" — 归类整理
- "更新 README" — 刷新文档
- "推送仓库" — 提交并推送

## 当前配置

- **默认 Agent**: openwork
- **MCP**: chrome-devtools
- **插件**: opencode-scheduler

## 使用示例

```bash
# 添加数学作业
echo "题目内容" > subjects/math/代数练习.md

# 添加笔记
echo "学习笔记内容" > notes/2026-02-08-英语笔记.md

# 推送仓库
git add .
git commit -m "添加新内容"
git push
```

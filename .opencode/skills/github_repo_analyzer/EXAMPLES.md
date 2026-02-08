# GitHub 仓库分析示例

本文档提供不同类型 GitHub 仓库的分析示例，展示如何使用 `github_repo_analyzer` 技能。

## 示例 1：分析 Web 框架（React）

### 输入
```
分析这个 GitHub 仓库：https://github.com/facebook/react
```

### 分析流程
1. 解析 URL：`facebook`/`react`
2. 获取仓库信息：
   - Stars: 220K+, Forks: 45K+
   - 主要语言：JavaScript, TypeScript
   - 许可证：MIT
   - 描述："The library for web and native user interfaces"
3. 分析技术栈：
   - 核心：JavaScript, TypeScript
   - 构建：Rollup, Babel
   - 测试：Jest
   - 包管理：npm, Yarn
4. 提取 README 内容：
   - 核心概念：组件、状态、生命周期
   - 安装：`npm install react`
   - 快速开始：创建第一个组件
5. 分析代码结构：
   - `/packages` - 核心包（react, react-dom, react-native）
   - `/fixtures` - 测试用例
   - `/scripts` - 构建脚本

### 输出（分析报告摘要）

```markdown
# React 仓库分析报告

## 项目概述
React 是由 Facebook 开发的用于构建用户界面的 JavaScript 库，用于构建可复用的 UI 组件。

## 核心功能
- 组件化开发
- 虚拟 DOM
- 单向数据流
- JSX 语法

## 技术栈
- **语言**: JavaScript (70%), TypeScript (20%), CSS (10%)
- **构建工具**: Rollup, Babel
- **测试**: Jest
- **包管理**: npm, Yarn

## 使用方法

### 安装
```bash
npm install react react-dom
```

### 快速开始
```javascript
import React from 'react';
import ReactDOM from 'react-dom/client';

function App() {
  return <h1>Hello, React!</h1>;
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
```

## 代码结构
```
react/
├── packages/
│   ├── react/           # 核心 React 库
│   ├── react-dom/       # DOM 渲染器
│   ├── react-native/    # React Native 渲染器
│   └── ...
├── fixtures/            # 测试用例和示例
├── scripts/             # 构建和发布脚本
└── ...
```
```

---

## 示例 2：分析 CLI 工具（Vite）

### 输入
```
帮我分析一下这个工具：https://github.com/vitejs/vite
```

### 分析流程
1. 解析 URL：`vitejs`/`vite`
2. 获取仓库信息：
   - Stars: 65K+, Forks: 6K+
   - 主要语言：TypeScript
   - 许可证：MIT
   - 描述："Next generation frontend tooling"
3. 分析技术栈：
   - 核心：TypeScript
   - 依赖：esbuild, rollup
   - 测试：Vitest
   - 支持：Vue, React, Svelte 等框架
4. 提取 README 内容：
   - 特性：极速热更新、优化的构建、插件系统
   - 安装：`npm create vite@latest`
   - 命令：`vite dev`, `vite build`, `vite preview`
5. 分析代码结构：
   - `/packages` - 核心包（vite, @vitejs/plugin-vue, @vitejs/plugin-react）
   - `/playground` - 测试项目
   - `/docs` - 文档

### 输出（分析报告摘要）

```markdown
# Vite 仓库分析报告

## 项目概述
Vite 是下一代前端构建工具，由 Vue.js 作者尤雨溪开发，提供极速的开发体验和优化的生产构建。

## 核心功能
- 极速冷启动（使用 esbuild）
- 即时热更新（HMR）
- 优化的生产构建（使用 Rollup）
- 插件系统
- 多框架支持（Vue, React, Svelte, etc.）

## 技术栈
- **语言**: TypeScript (90%), JavaScript (10%)
- **构建引擎**: esbuild (dev), Rollup (prod)
- **测试**: Vitest
- **包管理**: pnpm

## 使用方法

### 创建项目
```bash
# 使用 npm
npm create vite@latest my-app

# 使用 yarn
yarn create vite my-app

# 使用 pnpm
pnpm create vite my-app
```

### 开发命令
```bash
# 启动开发服务器
vite dev

# 构建生产版本
vite build

# 预览生产构建
vite preview
```

### 配置文件
```javascript
// vite.config.js
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 3000
  }
})
```

## 代码结构
```
vite/
├── packages/
│   ├── vite/               # 核心 Vite 包
│   ├── plugin-vue/         # Vue 插件
│   ├── plugin-react/       # React 插件
│   └── ...
├── playground/             # 测试和示例项目
├── docs/                   # 文档源码
└── scripts/                # 构建脚本
```

## 插件生态
- 官方插件：@vitejs/plugin-vue, @vitejs/plugin-react
- 社区插件：vite-plugin-pwa, vite-plugin-svelte, etc.
```

---

## 示例 3：分析 Python 库（Pandas）

### 输入
```
这个项目是做什么的？https://github.com/pandas-dev/pandas
```

### 分析流程
1. 解析 URL：`pandas-dev`/`pandas`
2. 获取仓库信息：
   - Stars: 42K+, Forks: 18K+
   - 主要语言：Python, Cython
   - 许可证：BSD-3-Clause
   - 描述："Flexible and powerful data analysis / manipulation library"
3. 分析技术栈：
   - 核心：Python, Cython
   - 依赖：NumPy, python-dateutil
   - 构建：Cython, setuptools
   - 测试：pytest
4. 提取 README 内容：
   - 核心数据结构：DataFrame, Series
   - 安装：`pip install pandas` or `conda install pandas`
   - 主要功能：数据清洗、转换、分析、可视化
5. 分析代码结构：
   - `/pandas` - 核心代码
   - `/pandas/core` - 核心数据结构和算法
   - `/pandas/io` - 数据输入输出
   - `/pandas/tests` - 测试用例

### 输出（分析报告摘要）

```markdown
# Pandas 仓库分析报告

## 项目概述
Pandas 是 Python 数据分析和处理的强大库，提供 DataFrame 和 Series 数据结构，以及丰富的数据操作功能。

## 核心功能
- DataFrame 和 Series 数据结构
- 数据清洗和转换
- 数据聚合和分组
- 时间序列分析
- 数据 I/O（CSV, Excel, SQL, JSON 等）
- 数据可视化集成

## 技术栈
- **语言**: Python (70%), Cython (20%), C (10%)
- **核心依赖**: NumPy, python-dateutil, pytz
- **构建工具**: Cython, setuptools, meson
- **测试框架**: pytest

## 使用方法

### 安装
```bash
# 使用 pip
pip install pandas

# 使用 conda
conda install pandas

# 安装最新开发版
pip install git+https://github.com/pandas-dev/pandas.git
```

### 快速开始
```python
import pandas as pd
import numpy as np

# 创建 DataFrame
df = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6],
    'C': [7, 8, 9]
})

# 读取 CSV
df = pd.read_csv('data.csv')

# 数据操作
df.head()
df.describe()
df.groupby('A').sum()

# 数据清洗
df.dropna()
df.fillna(0)
```

### 核心数据结构

#### DataFrame
二维表格数据结构，类似 Excel 表格或 SQL 表

```python
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['New York', 'London', 'Paris']
})
```

#### Series
一维数组，带索引的标签数据

```python
s = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
```

## 代码结构
```
pandas/
├── pandas/
│   ├── __init__.py
│   ├── core/
│   │   ├── frame.py      # DataFrame
│   │   ├── series.py     # Series
│   │   ├── indexing.py   # 索引操作
│   │   └── ...
│   ├── io/
│   │   ├── parsers.py    # CSV 解析
│   │   ├── excel.py      # Excel 读写
│   │   ├── sql.py        # SQL 数据库
│   │   └── ...
│   ├── plotting/         # 数据可视化
│   └── tseries/          # 时间序列分析
├── tests/
│   ├── test_frame.py
│   └── ...
└── asv_bench/           # 性能基准测试
```

## 生态系统集成
- **NumPy**: 底层数组操作
- **Matplotlib**: 数据可视化
- **Scikit-learn**: 机器学习
- **Statsmodels**: 统计分析
- **Seaborn**: 高级可视化
```

---

## 示例 4：批量分析多个仓库

### 输入
```
帮我分析以下 GitHub 仓库：
1. https://github.com/microsoft/vscode
2. https://github.com/torvalds/linux
3. https://github.com/nodejs/node
```

### 分析流程
1. 解析所有 URL
2. 对每个仓库并行执行分析
3. 生成批量分析报告
4. 提供比较摘要

### 输出（批量摘要）

```markdown
# GitHub 仓库批量分析报告

## 分析列表
- microsoft/vscode - 代码编辑器
- torvalds/linux - Linux 内核
- nodejs/node - Node.js 运行时

## 统计摘要
| 仓库 | Stars | 语言 | 主要用途 |
|------|-------|------|----------|
| vscode | 160K+ | TypeScript | 代码编辑器 |
| linux | 180K+ | C | 操作系统内核 |
| node | 110K+ | C++ | JavaScript 运行时 |

## 详细报告
（每个仓库的完整分析从略）
```

---

## 使用技巧

### 1. 提供具体需求
好的提问："我想了解这个项目的技术栈和使用方法：https://github.com/facebook/react"
不好的提问："这是个什么项目"（缺少链接）

### 2. 关注重点
如果只想了解某一方面，明确指出：
- "帮我分析这个库的技术栈: URL"
- "这个工具怎么用，给我快速开始指南: URL"

### 3. 私有仓库分析
如果是私有仓库，确保：
1. 你有访问权限
2. 已配置 GITHUB_TOKEN
3. 使用 SSH URL 或 HTTPS URL 均可

### 4. 处理大型仓库
对于非常大的仓库：
- 分析可能需要 1-3 分钟
- 可以指定只分析某个子目录
- 使用 `--depth` 参数限制分析深度

# GitHub API 参考文档

GitHub仓库分析器使用GitHub API v4 (GraphQL) 和 v3 (REST) 两种方式获取仓库信息。

## API 认证

### 获取 Personal Access Token

1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"
3. 选择以下权限：
   - `repo` - 访问私有仓库
   - `public_repo` - 访问公开仓库（只读）
4. 点击 "Generate token"
5. 复制生成的token（只显示一次）

### 配置 Token

```bash
# 方法一：环境变量（推荐）
export GITHUB_TOKEN=your_token_here

# 方法二：配置文件
# 在项目根目录创建 .env 文件
echo "GITHUB_TOKEN=your_token_here" > .env
```

## GraphQL API (v4)

### 获取仓库基本信息

```graphql
query {
  repository(owner: "facebook", name: "react") {
    name
    description
    url
    stargazerCount
    forkCount
    updatedAt
    licenseInfo {
      name
    }
    languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
      edges {
        size
        node {
          name
          color
        }
      }
    }
  }
}
```

### 获取README内容

```graphql
query {
  repository(owner: "facebook", name: "react") {
    object(expression: "HEAD:README.md") {
      ... on Blob {
        text
      }
    }
  }
}
```

### 获取目录结构

```graphql
query {
  repository(owner: "facebook", name: "react") {
    object(expression: "HEAD:") {
      ... on Tree {
        entries {
          name
          type
          mode
        }
      }
    }
  }
}
```

## REST API (v3)

### 获取仓库信息

```http
GET /repos/{owner}/{repo}
```

响应示例：
```json
{
  "id": 10270250,
  "name": "react",
  "full_name": "facebook/react",
  "description": "The library for web and native user interfaces.",
  "stargazers_count": 220000,
  "forks_count": 45000,
  "language": "JavaScript",
  "license": {
    "name": "MIT License"
  },
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### 获取语言统计

```http
GET /repos/{owner}/{repo}/languages
```

响应示例：
```json
{
  "JavaScript": 583412,
  "TypeScript": 234561,
  "CSS": 89234
}
```

### 获取内容

```http
GET /repos/{owner}/{repo}/contents/{path}
```

响应示例：
```json
{
  "type": "file",
  "name": "README.md",
  "path": "README.md",
  "download_url": "https://raw.githubusercontent.com/.../README.md"
}
```

### Rate Limit

```http
GET /rate_limit
```

响应示例：
```json
{
  "resources": {
    "core": {
      "limit": 5000,
      "remaining": 4999,
      "reset": 1372700873
    }
  }
}
```

**限制说明：**
- 认证用户：每小时 5,000 次请求
- 未认证用户：每小时 60 次请求

## Python 调用示例

### 使用 requests 调用 REST API

```python
import requests

headers = {
    'Authorization': f'token {GITHUB_TOKEN}',
    'Accept': 'application/vnd.github.v3+json'
}

# 获取仓库信息
response = requests.get(
    'https://api.github.com/repos/facebook/react',
    headers=headers
)
repo_data = response.json()
```

### 使用 requests 调用 GraphQL API

```python
import requests

query = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    name
    description
    stargazerCount
  }
}
"""

variables = {
    "owner": "facebook",
    "name": "react"
}

response = requests.post(
    'https://api.github.com/graphql',
    json={'query': query, 'variables': variables},
    headers=headers
)
```

## 常见错误处理

### 401 Unauthorized

```python
if response.status_code == 401:
    print("认证失败，请检查GITHUB_TOKEN是否正确")
```

### 404 Not Found

```python
if response.status_code == 404:
    print("仓库不存在或没有访问权限")
```

### 403 Rate Limit Exceeded

```python
if response.status_code == 403:
    reset_time = response.headers.get('X-RateLimit-Reset')
    print(f"API限制已达到，重置时间: {reset_time}")
```

### GraphQL 错误

```python
if 'errors' in response.json():
    for error in response.json()['errors']:
        print(f"GraphQL Error: {error['message']}")
```

## 最佳实践

1. **缓存API响应**：避免重复请求相同数据
2. **处理分页**：对于大量数据使用分页获取
3. **优雅降级**：当API不可用时提供备选方案
4. **错误重试**：实现指数退避重试机制
5. **Token安全**：不要将token硬编码在代码中

## 相关资源

- [GitHub GraphQL API Docs](https://docs.github.com/en/graphql)
- [GitHub REST API Docs](https://docs.github.com/en/rest)
- [GitHub API Explorer](https://docs.github.com/en/graphql/overview/explorer)

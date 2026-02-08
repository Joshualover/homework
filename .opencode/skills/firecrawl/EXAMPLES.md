# Firecrawl 使用示例

## 1. 单页抓取 (Scrape)

### 基础抓取
```
帮我抓取 https://example.com 的内容
```

### 只提取主体内容
```
抓取 https://news.example.com/article-123 的主体内容（去掉导航栏和页脚）
```

### 多种格式输出
```
抓取 https://example.com，同时获取markdown和HTML格式
```

### 包含截图
```
抓取 https://example.com 并保存截图
```

## 2. 全站爬取 (Crawl)

### 爬取文档网站
```
爬取 https://docs.python.org 整个文档站点，最多50个页面
```

### 爬取博客
```
爬取 https://blog.example.com 的所有文章，限制20个页面
```

### 爬取产品目录
```
爬取 https://shop.example.com 的所有产品页面
```

## 3. URL映射 (Map)

### 获取所有链接
```
获取 https://example.com 网站的所有URL列表
```

### 过滤特定URL
```
从 https://docs.example.com 获取所有包含 "api" 的URL
```

### 快速发现页面
```
映射 https://example.com 的所有页面结构（不抓取内容）
```

## 4. 网络搜索 (Search)

### 搜索新闻
```
搜索 "AI最新进展 2026" 并返回前5条结果的完整内容
```

### 搜索技术文档
```
搜索 "React hooks 教程" 并获取前10个结果的markdown内容
```

### 搜索竞品信息
```
搜索 "Python web框架对比" 并返回结果
```

## 5. 智能提取 (Extract)

### 提取新闻标题
```
从 https://news.ycombinator.com 提取前10条新闻的标题、链接和点赞数
```

### 提取产品信息
```
从 https://amazon.com/dp/PRODUCT_ID 提取产品名称、价格、评分和描述
```

### 提取联系信息
```
从 https://company.example.com/contact 提取所有邮箱地址和电话号码
```

### 使用JSON Schema
```
从 https://example.com/products 提取产品列表，使用这个schema：
{
  "type": "object",
  "properties": {
    "products": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "price": {"type": "number"},
          "in_stock": {"type": "boolean"}
        }
      }
    }
  }
}
```

## 6. 组合使用

### 先映射再爬取
```
先获取 https://example.com 的所有URL，然后爬取其中包含 "/blog/" 的页面
```

### 搜索后提取
```
搜索 "Python教程网站"，然后从结果中提取每个网站的标题和简介
```

### 竞品分析
```
分析竞品网站 https://competitor.com 的结构和内容：
1. 先映射所有页面
2. 爬取产品和定价页面
3. 提取产品特性和价格信息
```

## 7. 实际应用场景

### 内容采集
```
帮我采集 https://techblog.example.com 上所有关于AI的文章
```

### 数据监控
```
每天爬取 https://price.example.com/product-123，监控价格变化
```

### SEO分析
```
分析 https://example.com 的所有页面，提取标题、描述和关键词
```

### 知识库构建
```
爬取 https://docs.example.com 的所有文档，用于构建知识库
```

### 学术研究
```
搜索并抓取关于"transformer架构"的前20篇论文摘要
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| url | 目标URL或搜索关键词 | 必需 |
| action | 操作类型: scrape/crawl/map/search/extract | scrape |
| formats | 输出格式: markdown/html/links/screenshot | markdown |
| limit | 最大页面/结果数 | 10 |
| only_main_content | 是否只提取主体内容 | false (优化后默认) |
| prompt | 提取指令或搜索过滤词 | - |
| schema | JSON Schema（用于extract） | - |

## 8. 批量爬取完整工作流 (实战示例)

### 完整教程网站爬取

```
帮我把这个教程网站的所有页面都爬取下来并保存为markdown文件：
https://claudecode.tangshuang.net/tutorial
```

**执行流程**：
1. 先使用 map 操作获取所有85个URL
2. 创建本地文件夹存放文件
3. 逐个页面爬取，遵守速率限制（每3个请求等待20秒）
4. 自动跳过需要JavaScript动态加载的页面
5. 对失败页面进行重试（使用 onlyMainContent=False）
6. 最终成功获取75个页面（73.5%成功率）

### 处理爬取失败的页面

```
重新爬取之前失败的13个页面，使用不同的方法
```

**重试策略**：
- 方法1：使用 onlyMainContent=False 获取完整页面
- 方法2：尝试多种格式组合（markdown + html）
- 结果：成功恢复4个页面

### 批量爬取优化技巧

```
爬取这个文档网站，并优化处理速度：
https://docs.example.com
```

**优化措施**：
1. 使用 map 快速获取URL列表（不消耗抓取配额）
2. 检查本地已存在的文件，避免重复下载
3. 对失败页面单独记录并重试
4. 遵守API速率限制，避免被阻断

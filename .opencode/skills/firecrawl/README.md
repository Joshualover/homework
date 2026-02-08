# Firecrawl 网页数据抓取技能

使用 [Firecrawl API](https://firecrawl.dev) 进行专业网页数据抓取的 Claude Code 技能。

## 功能特性

- **单页抓取** - 提取单个URL的内容，支持多种输出格式
- **全站爬取** - 自动发现并爬取整个网站
- **URL映射** - 快速获取网站所有URL列表
- **网络搜索** - 搜索并返回完整抓取内容
- **智能提取** - 使用AI提取结构化数据

## 安装步骤

### 1. 获取 API 密钥

访问 [firecrawl.dev](https://firecrawl.dev) 注册并获取 API 密钥。

### 2. 配置环境变量

在您的系统上设置 `FIRECRAWL_API_KEY` 环境变量：

**Windows (PowerShell)**:
```powershell
[System.Environment]::SetEnvironmentVariable('FIRECRAWL_API_KEY', 'your-api-key-here', 'User')
```

**Windows (CMD)**:
```cmd
setx FIRECRAWL_API_KEY "your-api-key-here"
```

**Linux/Mac**:
```bash
export FIRECRAWL_API_KEY="your-api-key-here"
echo 'export FIRECRAWL_API_KEY="your-api-key-here"' >> ~/.bashrc
```

### 3. 安装 Python 依赖

```bash
cd .claude/skills/firecrawl/scripts
pip install -r requirements.txt
```

## 使用方法

### 触发技能

使用以下关键词触发本技能：
- "帮我抓取这个网页"
- "爬取这个网站"
- "提取网页数据"
- "firecrawl"

### 示例用法

**抓取单个页面**:
```
帮我抓取 https://example.com 的内容
```

**爬取整个网站**:
```
爬取 https://docs.example.com 网站，最多10个页面
```

**获取网站所有URL**:
```
获取 https://example.com 的所有URL
```

**网络搜索**:
```
搜索"最新AI新闻"并返回结果
```

**结构化数据提取**:
```
从 https://news.ycombinator.com 提取前10条新闻标题和链接
```

## API 费用

Firecrawl API 使用按量计费，具体价格请参考官方网站。建议：
- 优先使用 `map` 操作获取URL列表
- 合理设置 `limit` 参数控制爬取数量
- 测试时使用少量页面验证效果

## 故障排除

**API密钥错误**: 确保环境变量 `FIRECRAWL_API_KEY` 已正确设置

**爬取失败**: 某些网站可能有更强的反爬虫保护，尝试使用 `scrape` 而非 `crawl`

**超时**: 大型网站爬取可能需要较长时间，请耐心等待

## 参考资料

- [Firecrawl 官方文档](https://docs.firecrawl.dev)
- [Firecrawl API 参考](https://docs.firecrawl.dev/api-reference)

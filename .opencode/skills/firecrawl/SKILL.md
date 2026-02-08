---
name: firecrawl
description: 专业网页数据抓取技能，使用Firecrawl API从网站提取、爬取、搜索和结构化数据。支持单页抓取、全站爬取、URL映射、网络搜索和AI智能提取。适用于内容采集、数据挖掘、竞品分析等场景。触发关键词：网页抓取、网站爬取、数据提取、firecrawl、scrape、crawl。
---

[技能说明]
Firecrawl是一个专业的网页数据抓取技能，使用Firecrawl API将网站转换为LLM就绪的Markdown格式，并支持结构化数据提取。该技能能够处理JavaScript渲染、反爬虫机制、PDF解析等复杂场景，为AI提供高质量的网页内容。

[核心能力]
- **单页抓取（Scrape）**：从单个URL提取内容，支持Markdown、HTML、截图等多种输出格式，可选择性提取主体内容
- **全站爬取（Crawl）**：自动发现并爬取网站的所有可访问子页面，支持设置页面数量限制
- **URL映射（Map）**：快速获取网站所有URL列表，无需抓取内容，支持搜索过滤
- **网络搜索（Search）**：在网络上搜索并返回抓取后的完整内容
- **智能提取（Extract）**：使用AI从网页中提取结构化数据，支持自然语言指令和JSON schema定义

[执行流程]
第一步：确认需求与API配置
    - 确认用户要执行的操作类型（抓取/爬取/映射/搜索/提取）
    - 检查是否已配置FIRECRAWL_API_KEY环境变量
    - 如果未配置，提示用户从firecrawl.dev获取API密钥

第二步：选择操作模式
    抓取模式（Scrape）：
    - 获取目标URL
    - 确认输出格式（markdown/html/links/screenshot）
    - 确认是否只提取主体内容

    爬取模式（Crawl）：
    - 获取目标网站URL
    - 设置爬取页面数量限制
    - 确认输出格式

    映射模式（Map）：
    - 获取目标网站URL
    - 可选：设置搜索过滤条件

    搜索模式（Search）：
    - 获取搜索关键词
    - 设置返回结果数量限制

    提取模式（Extract）：
    - 获取目标URL
    - 获取提取指令（自然语言描述）
    - 可选：获取JSON schema定义

第三步：执行数据获取
    - 调用scripts/firecrawl.py执行对应操作
    - 传入必要的参数（action, url, formats, limit等）
    - 处理API响应和错误

第四步：结果处理与返回
    - 解析API返回的JSON数据
    - 提取markdown内容、元数据、结构化数据
    - 以用户友好的格式呈现结果

[注意事项]
- 必须配置FIRECRAWL_API_KEY环境变量才能使用本技能
- API密钥可从https://firecrawl.dev获取
- 爬取操作可能需要较长时间，请耐心等待
- 注意遵守目标网站的robots.txt和服务条款
- 大规模爬取可能产生API费用，请合理设置limit参数
- 某些网站可能有反爬虫保护，Firecrawl会自动处理大多数情况

[最佳实践]
基于生产环境经验，本技能已集成以下优化策略：

1. **智能重试机制**
   - 首次尝试使用默认设置
   - 如果失败，自动使用 onlyMainContent=False 重试
   - 仍失败时，尝试多种格式组合（markdown + html）

2. **JavaScript 页面处理**
   - 默认使用 onlyMainContent=False 获取完整页面
   - 自动检测并跳过 "Loading article..." 占位符
   - 对于需要客户端渲染的页面，可能仍需手动访问

3. **速率限制管理**
   - 免费版 API 每分钟限制 3 个请求
   - 批量爬取时自动添加延迟（每3个请求等待20秒）
   - 遇到速率限制错误时，建议等待后重试

4. **错误处理建议**
   - "All scraping engines failed": 网站可能暂时不可用或URL错误
   - "Loading article...": 页面使用JavaScript动态加载，无法完全抓取
   - "Rate limit exceeded": 需要等待或升级API计划

5. **批量爬取优化**
   - 先使用 map 操作获取所有URL列表
   - 检查哪些页面已下载，避免重复请求
   - 对失败页面进行针对性重试

# 文档拼接技能使用示例

本文档提供详细的使用示例，帮助你快速掌握文档拼接技能的使用方法。

## 目录

- [基础示例](#基础示例)
- [Word文档合并](#word文档合并)
- [PDF文档合并](#pdf文档合并)
- [混合格式合并](#混合格式合并)
- [批量处理](#批量处理)
- [增强功能](#增强功能)
- [高级场景](#高级场景)

## 基础示例

### 示例1：简单的两个Word文档合并

**场景**：将两个章节文档合并成一个完整文档

**输入**：
```
用户：帮我把chapter1.docx和chapter2.docx合并成一个文档
```

**执行流程**：
```
[1/6] 验证文档...
  ✓ chapter1.docx
  ✓ chapter2.docx
✅ 有效文档：2 个

[2/6] 检测文档格式...
  chapter1.docx: DOCX
  chapter2.docx: DOCX

格式统计：
  - Word (.docx): 2 个

[3/6] 选择合并策略...
合并策略：纯Word合并

[4/6] 执行文档合并...
  处理：chapter1.docx
  处理：chapter2.docx
  ✅ 文档已保存：merged.docx

[5/6] 生成合并报告...
✅ 合并成功！
📁 输出文件：merged.docx
📊 文件大小：1.25 MB
```

**输出**：`merged.docx`

---

## Word文档合并

### 示例2：多个Word文档按顺序合并

**场景**：合并论文的多个章节

**命令行**：
```bash
python merge_documents.py --files \
  chapter1_introduction.docx \
  chapter2_literature_review.docx \
  chapter3_methodology.docx \
  chapter4_results.docx \
  chapter5_conclusion.docx \
  --output thesis_complete.docx
```

**输出**：
- `thesis_complete.docx` - 合并后的完整论文
- `thesis_complete_report.txt` - 合并报告

**预期结果**：
```
============================================================
文档合并报告
============================================================
生成时间：2026-01-09 10:30:45
处理时间：15.32秒

✅ 成功合并：5 个文档
  - chapter1_introduction.docx (0.45MB)
  - chapter2_literature_review.docx (0.52MB)
  - chapter3_methodology.docx (0.38MB)
  - chapter4_results.docx (0.41MB)
  - chapter5_conclusion.docx (0.35MB)

📁 输出文件：thesis_complete.docx
📊 文件大小：2.11MB

📈 统计信息：
  - 总文档数：5
  - 成功率：100.0%

============================================================
```

### 示例3：使用通配符合并Word文档

**场景**：合并所有章节文档（文件名按序号排列）

**命令行**：
```bash
python merge_documents.py --files chapter_*.docx --output complete_book.docx
```

**说明**：
- `chapter_*.docx` 会匹配所有以 `chapter_` 开头、`.docx` 结尾的文件
- 文件按字母顺序合并
- 自动检测并验证所有文件

---

## PDF文档合并

### 示例4：多个PDF文档合并

**场景**：合并扫描的多页合同文档

**命令行**：
```bash
python merge_documents.py --files \
  contract_page1.pdf \
  contract_page2.pdf \
  contract_page3.pdf \
  --output contract_complete.pdf \
  --format pdf
```

**输出**：
- `contract_complete.pdf` - 合并后的完整合同
- `contract_complete_report.txt` - 合并报告

### 示例5：批量合并PDF发票

**场景**：合并月度所有发票PDF

**命令行**：
```bash
python merge_documents.py --files invoice_2024_*.pdf --output invoices_2024_all.pdf --format pdf
```

**处理过程**：
```
[4/6] 执行文档合并...
  处理：invoice_2024_001.pdf
    - 页数：2
  处理：invoice_2024_002.pdf
    - 页数：3
  处理：invoice_2024_003.pdf
    - 页数：2
  ...
  处理：invoice_2024_030.pdf
    - 页数：2
  总页数：75
  ✅ 文档已保存：invoices_2024_all.pdf
```

---

## 混合格式合并

### 示例6：Word和PDF混合合并（输出Word）

**场景**：合并报告主体（Word）和附录（PDF）

**命令行**：
```bash
python merge_documents.py --files \
  report_main.docx \
  appendix_tables.pdf \
  appendix_charts.docx \
  --output report_complete.docx
```

**处理流程**：
```
[3/6] 选择合并策略...
合并策略：混合格式合并（输出Word）

⚠️  检测到混合格式，将转换为DOCX格式
⚠️  格式转换可能有5-10%的偏差

[4/6] 执行文档合并...
  处理：report_main.docx
  处理：appendix_tables.pdf (转换为Word)
  处理：appendix_charts.docx
  ✅ 文档已保存：report_complete.docx
```

### 示例7：Word和PDF混合合并（输出PDF）

**场景**：将多个Word文档转为PDF后合并

**命令行**：
```bash
python merge_documents.py --files \
  section1.docx \
  section2.docx \
  section3.docx \
  --output complete_report.pdf \
  --format pdf
```

**说明**：
- 所有Word文档先转换为PDF
- 然后合并成一个PDF文件
- 保持原始格式100%

---

## 批量处理

### 示例8：大批量文档合并（20+文档）

**场景**：合并整个项目文档库（30个文档）

**命令行**：
```bash
python merge_documents.py --files *.docx --output project_docs.docx --batch-size 15
```

**处理过程**：
```
[4/6] 执行文档合并...
  处理：doc01.docx
  处理：doc02.docx
  ...
  处理：doc15.docx
  批次1完成：15/30
  处理：doc16.docx
  处理：doc17.docx
  ...
  处理：doc30.docx
  批次2完成：30/30
  ✅ 文档已保存：project_docs.docx
```

**特点**：
- 自动分批处理（每批15个文档）
- 显示实时进度
- 优化内存使用

### 示例9：分章节合并大型文档

**场景**：将100页文档分成10部分，然后合并

**步骤1**：拆分文档
```bash
# 先使用PDF拆分工具（或手动拆分）
# 假设已拆分为：part1.pdf, part2.pdf, ..., part10.pdf
```

**步骤2**：合并文档
```bash
python merge_documents.py --files part*.pdf --output complete.pdf --format pdf
```

---

## 增强功能

### 示例10：添加封面页

**场景**：为书籍添加封面后合并所有章节

**命令行**：
```bash
python merge_documents.py --files \
  chapter*.docx \
  --cover book_cover.docx \
  --output book_with_cover.docx
```

**处理流程**：
```
[4/6] 执行文档合并...
  添加封面：book_cover.docx
  处理：chapter1.docx
  处理：chapter2.docx
  ...
  ✅ 文档已保存：book_with_cover.docx
```

**输出结构**：
```
book_with_cover.docx
├── 封面页（book_cover.docx）
├── 分页符
├── chapter1.docx 内容
├── 分页符
├── chapter2.docx 内容
└── ...
```

### 示例11：生成目录

**场景**：合并多章节文档并生成目录

**命令行**：
```bash
python merge_documents.py --files \
  chapter*.docx \
  --toc \
  --output book_with_toc.docx
```

**输出结构**：
```
book_with_toc.docx
├── 目录占位符
├── 说明文字（右键更新目录）
├── 分页符
├── chapter1.docx 内容
├── 分页符
├── chapter2.docx 内容
└── ...
```

**后续操作**：
1. 在Word中打开文档
2. 右键点击目录占位符
3. 选择"更新域"
4. 选择"更新整个目录"
5. 确认更新

### 示例12：封面+目录+章节

**场景**：完整的书籍文档合并

**命令行**：
```bash
python merge_documents.py --files \
  chapter*.docx \
  --cover cover.docx \
  --toc \
  --separator page \
  --output complete_book.docx
```

**参数说明**：
- `--cover cover.docx` - 添加封面
- `--toc` - 生成目录
- `--separator page` - 使用分页符分隔
- `--output complete_book.docx` - 输出文件

---

## 高级场景

### 示例13：合同批量处理

**场景**：合并50份合同文档，每份合同包含主文档和附件

**文件结构**：
```
contracts/
├── contract001_main.docx
├── contract001_attachment.pdf
├── contract002_main.docx
├── contract002_attachment.pdf
└── ...
```

**处理脚本**：
```bash
# 创建临时目录
mkdir temp_merged

# 循环处理每份合同
for i in {001..050}; do
  python merge_documents.py --files \
    contracts/contract${i}_main.docx \
    contracts/contract${i}_attachment.pdf \
    --output temp_merged/contract${i}_complete.pdf
done

# 合并所有合同
python merge_documents.py --files \
  temp_merged/*.pdf \
  --output all_contracts.pdf \
  --format pdf
```

### 示例14：学术论文拼接

**场景**：将论文的各个部分合并成最终文档

**文件列表**：
- `title_page.docx` - 标题页
- `abstract.docx` - 摘要
- `chapter1.docx` - 绪论
- `chapter2.docx` - 文献综述
- `chapter3.docx` - 方法
- `chapter4.docx` - 结果
- `chapter5.docx` - 讨论
- `references.docx` - 参考文献
- `appendix.docx` - 附录

**合并命令**：
```bash
python merge_documents.py --files \
  title_page.docx \
  abstract.docx \
  chapter*.docx \
  references.docx \
  appendix.docx \
  --cover title_page.docx \
  --toc \
  --separator page \
  --output final_thesis.docx
```

### 示例15：项目文档整理

**场景**：整理整个项目的所有文档

**文件结构**：
```
project_docs/
├── 00_project_proposal.docx
├── 01_requirements.docx
├── 02_design_spec.docx
├── 03_api_docs.docx
├── 04_user_manual.docx
├── 05_test_report.docx
└── 06_release_notes.docx
```

**合并命令**：
```bash
python merge_documents.py --files \
  project_docs/*.docx \
  --toc \
  --separator page \
  --output project_complete.docx
```

---

## 错误处理示例

### 示例16：处理损坏的文档

**场景**：合并时遇到损坏文档

**输入文件**：
- `doc1.docx` - 有效
- `doc2.docx` - 损坏
- `doc3.docx` - 有效

**执行结果**：
```
[1/6] 验证文档...
  ✓ doc1.docx
  ✗ doc2.docx - 文件为空
  ✓ doc3.docx
✅ 有效文档：2 个

[4/6] 执行文档合并...
  处理：doc1.docx
  处理：doc3.docx
  ✅ 文档已保存：merged.docx

[5/6] 生成合并报告...
❌ 合并失败：1 个文档
  - doc2.docx
```

**说明**：
- 损坏的文档自动跳过
- 继续处理其他有效文档
- 报告中记录失败的文档

### 示例17：处理加密的PDF

**场景**：合并时遇到加密PDF

**命令行**：
```bash
python merge_documents.py --files *.pdf --output merged.pdf --format pdf
```

**执行结果**：
```
[4/6] 执行文档合并...
  处理：doc1.pdf
  处理：doc2.pdf
  ❌ 处理失败：PDF文档已加密，请提供密码
```

**解决方案**：
1. 先解密加密的PDF
2. 然后重新合并

```bash
# 使用PDF工具解密（需要密码）
pdftk encrypted.pdf input_pw password output decrypted.pdf

# 重新合并
python merge_documents.py --files *.pdf --output merged.pdf --format pdf
```

---

## 作为Claude Skill使用

### 示例18：自然语言合并

**场景**：直接告诉Claude要合并文档

**对话示例1**：
```
用户：帮我把这三个Word文档合并成一个：报告1.docx、报告2.docx、报告3.docx

Claude：好的，我来帮你合并这三个Word文档。

[执行合并...]

✅ 合并完成！已生成 merged.docx
📊 文件大小：2.3 MB
📄 报告已保存：merged_report.txt

是否需要我添加封面页或生成目录？
```

**对话示例2**：
```
用户：合并所有合同PDF文件，生成一个完整的合同集

Claude：好的，我来帮你合并所有合同PDF文件。

[执行合并...]

✅ 合并完成！
📁 输出文件：all_contracts.pdf
📊 总页数：150页
📄 报告已保存：all_contracts_report.txt
```

**对话示例3**：
```
用户：把这本书的所有章节合并，添加封面和目录

Claude：好的，我来帮你合并所有章节并添加封面和目录。

封面文档是什么？
用户：cover.docx
Claude：好的，章节文件是哪些？
用户：chapter_*.docx

[执行合并...]

✅ 合并完成！
📁 输出文件：complete_book.docx
📊 文件大小：15.6 MB
📄 报告已保存：complete_book_report.txt

⚠️  记得在Word中右键更新目录以生成目录内容。
```

---

## 常见问题示例

### Q1：如何保持原文档的样式？

**示例**：
```bash
python merge_documents.py --files doc1.docx doc2.docx --output merged.docx
```

**说明**：
- 默认保留第一个文档的样式
- 其他文档的样式可能需要手动调整
- 建议所有文档使用相同的模板

### Q2：如何处理不同尺寸的PDF？

**示例**：
```bash
python merge_documents.py --files *.pdf --output merged.pdf --format pdf
```

**说明**：
- pypdf会自动保留每个页面的原始尺寸
- 不强制统一页面尺寸
- 输出PDF包含多种页面尺寸

### Q3：如何加快大批量处理速度？

**示例**：
```bash
# 使用更小的批次
python merge_documents.py --files *.docx --output merged.docx --batch-size 10

# 或者分多次处理
python merge_documents.py --files part1*.docx --output merged1.docx
python merge_documents.py --files part2*.docx --output merged2.docx
# 然后再合并merged1.docx和merged2.docx
```

---

## 总结

本文档提供了文档拼接技能的各种使用示例，包括：

- ✅ 基础的文档合并
- ✅ Word和PDF格式的处理
- ✅ 批量处理大量文档
- ✅ 使用封面和目录等增强功能
- ✅ 处理错误和异常情况
- ✅ 作为Claude Skill使用

希望这些示例能帮助你更好地使用文档拼接技能！

如有问题，请参考 README.md 或联系技术支持。

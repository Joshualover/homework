# 文档拼接技能使用手册

## 📋 功能特点

- 📄 **多格式支持** - 支持Word（.docx）和PDF（.pdf）文档智能合并
- 🔄 **跨格式合并** - Word与PDF混合拼接，自动格式转换
- 🎨 **保持排版** - 完整保留原样式、字体、图片、表格
- ⚡ **批量处理** - 一次合并10-50个文档，实时进度显示
- 🛡️ **质量保证** - 自动验证文档完整性，跳过损坏文档
- 📊 **详细报告** - 生成包含成功/失败文档列表、处理时间的报告
- 🎁 **增强功能** - 封面页、自动目录、页眉页脚、分页符控制

## 🚀 快速开始

### 场景1：合并多个Word文档

```
用户输入："把这些Word文档合并成一个：document1.docx、document2.docx、document3.docx"

技能将自动：
1. 验证文件有效性
2. 按顺序合并文档
3. 生成合并后的完整文档
4. 输出处理报告
```

### 场景2：Word+PDF混合合并

```
用户输入："合并这些文档，输出为Word格式：report.docx、appendix.pdf、summary.docx"

技能将自动：
1. 检测到混合格式
2. 询问输出格式偏好
3. 将PDF转换为Word
4. 合并所有文档
```

### 场景3：批量合并带封面和目录

```
用户输入："合并所有章节文档（chapter_1.docx到chapter_15.docx），添加封面页和目录"

技能将自动：
1. 批量处理15个文档
2. 显示实时进度
3. 添加封面页
4. 生成目录
5. 输出完整文档
```

## 📖 使用方法

### 作为Claude Skill使用

直接发送需求给Claude：

```
帮我把这5个Word文档按顺序合并
合并这些报告文档，生成一个带目录的完整报告
汇总所有合同文档（30个PDF文件）
```

### 命令行使用

#### 安装依赖

首先安装所需的Python包：

```bash
cd .claude/skills/document_merger/scripts
pip install -r requirements.txt
```

#### 基本命令

```bash
# 合并Word文档
python merge_documents.py --files doc1.docx doc2.docx doc3.docx --output merged.docx

# 使用通配符合并
python merge_documents.py --files chapter_*.docx --output book.docx

# 合并PDF文档
python merge_documents.py --files file1.pdf file2.pdf --output merged.pdf --format pdf

# 混合格式合并（默认转为Word）
python merge_documents.py --files doc.docx file.pdf --output merged.docx
```

#### 高级选项

```bash
# 添加封面页
python merge_documents.py --files *.docx --cover cover.docx --output report.docx

# 生成目录
python merge_documents.py --files chapter*.docx --toc --output book.docx

# 批量处理（每批20个文档）
python merge_documents.py --files *.docx --batch-size 20 --output merged.docx

# 自定义分隔符
python merge_documents.py --files *.docx --separator line --output merged.docx

# 验证文档
python merge_documents.py --verify document.docx
```

## 🎯 合并选项

| 选项 | 说明 | 示例 |
|------|------|------|
| `--files` | 待合并的文档列表（支持通配符） | `--files *.docx` 或 `--files a.docx b.pdf` |
| `--output` | 输出文件路径 | `--output result.docx` |
| `--format` | 输出格式（docx/pdf） | `--format pdf` |
| `--separator` | 分隔符类型（page/line/none） | `--separator page` |
| `--cover` | 封面文档路径 | `--cover title.docx` |
| `--toc` | 生成目录 | `--toc` |
| `--batch-size` | 批量处理大小（默认20） | `--batch-size 15` |
| `--verify` | 验证文档完整性 | `--verify file.docx` |

## 📁 支持的文档格式

### Word文档

- **.docx**（推荐）：Office 2007及以上版本
- **.doc**：需先转换到.docx格式
- **支持元素**：文本、图片、表格、样式、页眉页脚
- **格式保留率**：95%以上

### PDF文档

- **PDF版本**：1.4-2.0
- **支持元素**：文本、图片、矢量图、表格
- **格式保留率**：100%（PDF合并时）
- **不支持**：扫描版PDF（需要OCR处理）

## 📤 输出格式选择

### 输出为Word

**优点**：
- 便于后续编辑
- 可以调整格式和样式
- 文件相对较小

**缺点**：
- 跨文档样式可能不统一
- 复杂排版可能需要手动调整

**适用场景**：
- 需要进一步编辑的文档
- 需要统一格式的报告
- 协作编辑场景

### 输出为PDF

**优点**：
- 格式完全保留
- 兼容性好
- 适合发布和归档

**缺点**：
- 难以编辑
- 文件较大
- 格式转换可能有偏差

**适用场景**：
- 最终发布文档
- 长期归档
- 正式报告

## 🔧 批量处理指南

### 小批量（2-10个文档）

```bash
# 直接合并
python merge_documents.py --files doc1.docx doc2.docx ... doc10.docx --output merged.docx
```

**预计时间**：10-30秒

### 中批量（10-20个文档）

```bash
# 批量合并，显示进度
python merge_documents.py --files chapter_*.docx --batch-size 20 --output book.docx
```

**预计时间**：30秒-2分钟

### 大批量（20-50个文档）

```bash
# 分批处理，每批15个
python merge_documents.py --files *.docx --batch-size 15 --output merged.docx
```

**预计时间**：1-5分钟

**提示**：
- 超过50个文档建议分多次合并
- 使用SSD可显著提升处理速度
- 减少图片数量和分辨率可加快处理

## ❓ 常见问题

### Q1：合并后格式混乱怎么办？

**A**：建议使用以下方法：
- 合并前确保所有文档使用相同的模板和样式
- 在合并后手动调整样式
- 使用统一的样式模板（将第一个文档作为模板）

### Q2：能否保留原文档的页码？

**A**：默认会重新编排页码。如需保留原页码，可以：
- 在每个文档中手动添加页码
- 合并后在Word中重新设置页码格式

### Q3：PDF转换成Word后格式有偏差？

**A**：这是正常现象，特别是复杂排版。建议：
- 对于简单文本，偏差通常很小
- 对于复杂排版，建议直接输出PDF格式
- 转换后手动微调格式

### Q4：能否批量处理大量文档？

**A**：可以，但建议：
- 单次不超过50个文档
- 使用`--batch-size`参数控制批大小
- 超过50个文档分多次合并
- 确保有足够内存（建议≥8GB）

### Q5：文档合并失败怎么办？

**A**：按以下步骤排查：
1. 检查文档是否损坏（使用`--verify`选项）
2. 确认文档未在其他程序中打开
3. 检查文档是否加密（加密文档需要密码）
4. 确认文件路径正确
5. 查看错误报告了解具体原因

### Q6：如何处理扫描版PDF？

**A**：扫描版PDF超出本技能范围，建议：
- 使用OCR工具（如Adobe Acrobat）先转换为可编辑PDF
- 或手动输入文字内容
- 转换后再使用本技能合并

### Q7：合并后目录如何更新？

**A**：在生成的Word文档中：
1. 右键点击目录占位符
2. 选择"更新域"
3. 选择"更新整个目录"
4. 确认更新

### Q8：能否保留原文档的页眉页脚？

**A**：
- Word合并：默认保留第一个文档的页眉页脚
- PDF合并：完全保留每个文档的页眉页脚
- 如需自定义，建议合并后手动设置

## 💡 最佳实践

### 1. 合并前准备

- ✅ 确保所有文档使用相同的模板和样式
- ✅ 关闭所有文档，避免文件占用
- ✅ 备份原文件，防止数据丢失
- ✅ 检查文档是否损坏或加密
- ✅ 整理文件名，便于按顺序合并

### 2. 合并策略

- **简单文档**：直接合并，手动调整格式
- **复杂文档**：分批合并，逐步验证
- **正式文档**：先测试合并，后正式处理
- **大批量文档**：分批次处理，每批不超过20个

### 3. 质量控制

- ✅ 合并后检查页码、目录、交叉引用
- ✅ 验证图片、表格显示正常
- ✅ 打印预览检查排版效果
- ✅ 检查字体和样式是否统一
- ✅ 验证关键内容无丢失

### 4. 性能优化

- 减少图片数量和分辨率
- 压缩大文件后再合并
- 使用SSD提升处理速度
- 关闭不必要的程序释放内存
- 避免在高峰期处理大批量文档

### 5. 错误处理

- 文档损坏：跳过该文档，继续处理其他文档
- 文件占用：关闭占用该文件的程序后重试
- 内存不足：减少批大小或分批处理
- 格式不支持：转换格式后重试

## 📚 参考文档

- **REFERENCE_WORD_PROCESSING.md** - Word处理详解
- **REFERENCE_PDF_PROCESSING.md** - PDF处理详解
- **EXAMPLES.md** - 详细使用示例

## 🛠️ 技术支持

如遇问题，请提供以下信息：

1. 文档格式和大小
2. 文档数量
3. 错误信息或日志
4. 预期结果和实际结果的差异
5. 使用的命令行参数

---

**祝使用愉快！📄**

如有问题或建议，欢迎反馈。

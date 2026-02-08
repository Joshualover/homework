# Word处理参考文档

## python-docx库详解

### 安装

```bash
pip install python-docx
```

### 基本使用

#### 创建新文档

```python
from docx import Document

# 创建新文档
doc = Document()

# 添加段落
doc.add_paragraph("这是一个段落")

# 保存文档
doc.save('example.docx')
```

#### 读取现有文档

```python
from docx import Document

# 打开文档
doc = Document('example.docx')

# 读取段落
for paragraph in doc.paragraphs:
    print(paragraph.text)

# 读取表格
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            print(cell.text)
```

### 文档结构

#### Paragraph（段落）

```python
# 添加段落
para = doc.add_paragraph("段落文本")

# 设置段落样式
para.style = 'Heading 1'

# 设置对齐方式
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# 设置缩进
from docx.shared import Inches, Pt
para.left_indent = Inches(1.0)
para.right_indent = Inches(0.5)
para.first_line_indent = Inches(0.25)
```

#### Run（文本片段）

```python
# 添加run
run = para.add_run("这是run中的文本")

# 设置字体
run.font.name = '宋体'
run.font.size = Pt(12)
run.font.bold = True
run.font.italic = True
run.font.underline = True

# 设置颜色
from docx.shared import RGBColor
run.font.color.rgb = RGBColor(255, 0, 0)
```

#### Table（表格）

```python
# 添加表格
table = doc.add_table(rows=3, cols=3)

# 访问单元格
cell = table.cell(0, 0)
cell.text = "单元格文本"

# 设置表格样式
table.style = 'Light Grid Accent 1'

# 遍历表格
for row in table.rows:
    for cell in row.cells:
        print(cell.text)
```

#### 图片

```python
from docx.shared import Inches

# 添加图片
doc.add_picture('image.png', width=Inches(4.0))
```

#### 分页符

```python
# 添加分页符
doc.add_page_break()
```

### 样式系统

#### 内置样式

```python
# 标题样式
doc.add_paragraph('标题1', style='Heading 1')
doc.add_paragraph('标题2', style='Heading 2')
doc.add_paragraph('标题3', style='Heading 3')

# 正文样式
doc.add_paragraph('正文', style='Normal')

# 列表样式
doc.add_paragraph('项目符号', style='List Bullet')
doc.add_paragraph('编号列表', style='List Number')
```

#### 自定义样式

```python
from docx.shared import Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE

# 创建样式
styles = doc.styles
style = styles.add_style('CustomStyle', WD_STYLE_TYPE.PARAGRAPH)

# 设置字体
font = style.font
font.name = 'Arial'
font.size = Pt(12)
font.bold = True
font.color.rgb = RGBColor(0, 0, 0)

# 设置段落格式
para_format = style.paragraph_format
para_format.left_indent = Inches(0.5)
para_format.right_indent = Inches(0.5)
para_format.first_line_indent = Inches(0.25)
para_format.line_spacing = 1.5
```

### 页眉页脚

```python
# 获取第一节
section = doc.sections[0]

# 访问页眉
header = section.header
header_para = header.paragraphs[0]
header_para.text = "页眉文本"

# 访问页脚
footer = section.footer
footer_para = footer.paragraphs[0]
footer_para.text = "页脚文本"
```

### 页面设置

```python
from docx.shared import Inches, Pt

# 获取节
section = doc.sections[0]

# 设置页面尺寸
section.page_height = Inches(11.0)
section.page_width = Inches(8.5)

# 设置页边距
section.top_margin = Inches(1.0)
section.bottom_margin = Inches(1.0)
section.left_margin = Inches(1.0)
section.right_margin = Inches(1.0)
```

### 高级功能

#### 复制格式

```python
def copy_run_format(target_run, source_run):
    """复制run格式"""
    target_run.font.name = source_run.font.name
    target_run.font.size = source_run.font.size
    target_run.font.bold = source_run.font.bold
    target_run.font.italic = source_run.font.italic
    target_run.font.underline = source_run.font.underline

    if source_run.font.color and source_run.font.color.rgb:
        target_run.font.color.rgb = source_run.font.color.rgb
```

#### 复制段落

```python
def copy_paragraph(target_doc, source_para):
    """复制段落到目标文档"""
    new_para = target_doc.add_paragraph()

    # 复制样式
    new_para.style = source_para.style
    new_para.alignment = source_para.alignment

    # 复制run
    for run in source_para.runs:
        new_run = new_para.add_run(run.text)
        copy_run_format(new_run, run)
```

#### 复制表格

```python
def copy_table(target_doc, source_table):
    """复制表格到目标文档"""
    table = target_doc.add_table(
        rows=len(source_table.rows),
        cols=len(source_table.columns)
    )

    # 复制样式
    table.style = source_table.style

    # 复制内容
    for i, row in enumerate(source_table.rows):
        for j, cell in enumerate(row.cells):
            table.rows[i].cells[j].text = cell.text
```

### 常见问题

#### 1. 中文支持

python-docx默认支持中文，但需要设置字体：

```python
run.font.name = '宋体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
```

#### 2. 读取文档内容

```python
doc = Document('document.docx')

# 读取所有文本
full_text = []
for para in doc.paragraphs:
    full_text.append(para.text)

print('\n'.join(full_text))
```

#### 3. 获取文档统计

```python
doc = Document('document.docx')

# 段落数
paragraph_count = len(doc.paragraphs)

# 表格数
table_count = len(doc.tables)

# 字数
word_count = sum(len(p.text.split()) for p in doc.paragraphs)

# 字符数
char_count = sum(len(p.text) for p in doc.paragraphs)
```

#### 4. 处理损坏的文档

```python
try:
    doc = Document('damaged.docx')
except Exception as e:
    print(f"文档损坏：{str(e)}")
```

### 最佳实践

1. **使用上下文管理器**
   ```python
   # 不推荐
   doc = Document('file.docx')
   # 处理文档...
   doc.save('output.docx')

   # 推荐（手动管理资源）
   doc = Document('file.docx')
   try:
       # 处理文档...
       doc.save('output.docx')
   finally:
       # 清理资源
       pass
   ```

2. **异常处理**
   ```python
   try:
       doc = Document('file.docx')
       # 处理文档...
   except PermissionError:
       print("文件被占用")
   except Exception as e:
       print(f"错误：{str(e)}")
   ```

3. **批量处理**
   ```python
   from tqdm import tqdm

   files = ['file1.docx', 'file2.docx', 'file3.docx']

   for file in tqdm(files, desc="处理文档"):
       doc = Document(file)
       # 处理文档...
   ```

### 限制和注意事项

1. **不支持的格式**
   - .doc格式（旧版Word）需要先转换为.docx
   - 建议使用Office 2007及以上版本

2. **功能限制**
   - 不支持宏（VBA）
   - 不支持公式编辑器
   - 目录功能有限

3. **性能考虑**
   - 大文档（>100页）处理可能较慢
   - 大量图片会影响性能
   - 建议分批处理

### 参考资源

- python-docx官方文档：https://python-docx.readthedocs.io/
- Office Open XML规范：https://www.ecma-international.org/publications-and-standards/standards/ecma-376/

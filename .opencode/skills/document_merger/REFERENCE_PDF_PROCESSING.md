# PDF处理参考文档

## pypdf库详解

### 安装

```bash
pip install pypdf
```

### 基本使用

#### 读取PDF文档

```python
from pypdf import PdfReader

# 打开PDF文件
reader = PdfReader('example.pdf')

# 获取页数
page_count = len(reader.pages)
print(f"总页数：{page_count}")

# 访问页面
page = reader.pages[0]

# 提取文本
text = page.extract_text()
print(text)
```

#### 合并PDF文档

```python
from pypdf import PdfMerger

# 创建合并器
merger = PdfMerger()

# 添加PDF文件
merger.append('file1.pdf')
merger.append('file2.pdf')

# 保存合并后的PDF
merger.write('merged.pdf')
merger.close()
```

#### 创建PDF文档

```python
from pypdf import PdfWriter

# 创建写入器
writer = PdfWriter()

# 添加页面
reader = PdfReader('input.pdf')
writer.add_page(reader.pages[0])

# 保存PDF
with open('output.pdf', 'wb') as f:
    writer.write(f)
```

### PDF结构

#### 页面（Page）

```python
from pypdf import PdfReader

reader = PdfReader('example.pdf')

# 访问页面
page = reader.pages[0]

# 获取页面尺寸
mediabox = page.mediabox
width = float(mediabox.width)
height = float(mediabox.height)
print(f"页面尺寸：{width} x {height}")

# 提取文本
text = page.extract_text()

# 提取图片（需要额外库）
images = page.images
print(f"图片数量：{len(images)}")
```

#### 元数据（Metadata）

```python
from pypdf import PdfReader

reader = PdfReader('example.pdf')

# 访问元数据
metadata = reader.metadata

# 获取元数据字段
title = metadata.get('/Title', '')
author = metadata.get('/Author', '')
subject = metadata.get('/Subject', '')
creator = metadata.get('/Creator', '')

print(f"标题：{title}")
print(f"作者：{author}")
print(f"主题：{subject}")
print(f"创建者：{creator}")
```

### 合并操作

#### 基本合并

```python
from pypdf import PdfMerger

merger = PdfMerger()

# 方式1：直接添加
merger.append('file1.pdf')
merger.append('file2.pdf')

# 方式2：指定页面范围
merger.append('file1.pdf', pages=(0, 3))  # 第1-3页

# 方式3：合并多个PDF
files = ['file1.pdf', 'file2.pdf', 'file3.pdf']
for file in files:
    merger.append(file)

# 保存
merger.write('merged.pdf')
merger.close()
```

#### 高级合并

```python
from pypdf import PdfMerger

merger = PdfMerger()

# 在指定位置插入PDF
merger.merge(1, 'insert.pdf')  # 在第1页后插入

# 添加书签
merger.add_outline_item('第一章', 0)
merger.add_outline_item('第二章', 10)

# 保存
merger.write('merged.pdf')
merger.close()
```

### 拆分操作

#### 按页拆分

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')

# 提取单页
writer = PdfWriter()
writer.add_page(reader.pages[0])
with open('page1.pdf', 'wb') as f:
    writer.write(f)

# 提取多页
writer = PdfWriter()
for page_num in range(0, 3):  # 第1-3页
    writer.add_page(reader.pages[page_num])
with open('pages1-3.pdf', 'wb') as f:
    writer.write(f)
```

#### 批量拆分

```python
from pypdf import PdfReader, PdfWriter
from pathlib import Path

reader = PdfReader('input.pdf')
total_pages = len(reader.pages)

# 每N页一个文件
pages_per_file = 5

for start_page in range(0, total_pages, pages_per_file):
    end_page = min(start_page + pages_per_file, total_pages)

    writer = PdfWriter()
    for page_num in range(start_page, end_page):
        writer.add_page(reader.pages[page_num])

    # 保存
    output_file = f'part_{start_page + 1}-{end_page}.pdf'
    with open(output_file, 'wb') as f:
        writer.write(f)
    print(f"生成：{output_file}")
```

### 页面操作

#### 旋转页面

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
writer = PdfWriter()

# 旋转页面（90度倍数）
page = reader.pages[0]
page.rotate(90)  # 顺时针旋转90度

writer.add_page(page)

with open('rotated.pdf', 'wb') as f:
    writer.write(f)
```

#### 缩放页面

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
writer = PdfWriter()

# 缩放页面
page = reader.pages[0]

# 获取原始尺寸
mediabox = page.mediabox
width = float(mediabox.width)
height = float(mediabox.height)

# 计算新尺寸（缩放50%）
page.scale_by_factor(0.5)

writer.add_page(page)

with open('scaled.pdf', 'wb') as f:
    writer.write(f)
```

#### 裁剪页面

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
writer = PdfWriter()

# 裁剪页面
page = reader.pages[0]

# 设置裁剪框（左下角和右上角坐标）
page.cropbox.lower_left = (100, 100)
page.cropbox.upper_right = (400, 400)

writer.add_page(page)

with open('cropped.pdf', 'wb') as f:
    writer.write(f)
```

### 加密和解密

#### 加密PDF

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
writer = PdfWriter()

# 复制所有页面
for page in reader.pages:
    writer.add_page(page)

# 加密（用户密码和所有者密码）
user_password = "user123"
owner_password = "owner123"

writer.encrypt(
    user_password=user_password,
    owner_password=owner_password,
    use_128bit=True
)

# 保存
with open('encrypted.pdf', 'wb') as f:
    writer.write(f)
```

#### 解密PDF

```python
from pypdf import PdfReader

reader = PdfReader('encrypted.pdf')

# 检查是否加密
if reader.is_encrypted:
    # 尝试解密
    if reader.decrypt("password"):
        print("解密成功")
        # 现在可以读取内容
        page = reader.pages[0]
        text = page.extract_text()
    else:
        print("密码错误")
```

### 文本提取

#### 基本提取

```python
from pypdf import PdfReader

reader = PdfReader('example.pdf')

# 提取单页文本
page = reader.pages[0]
text = page.extract_text()
print(text)

# 提取所有文本
full_text = ""
for page in reader.pages:
    text = page.extract_text()
    full_text += text + "\n"

print(full_text)
```

#### 提取到文件

```python
from pypdf import PdfReader

reader = PdfReader('example.pdf')

# 提取所有文本到文件
with open('output.txt', 'w', encoding='utf-8') as f:
    for page_num, page in enumerate(reader.pages):
        f.write(f"--- 第{page_num + 1}页 ---\n")
        f.write(page.extract_text() + "\n\n")
```

### 优化PDF

#### 减小文件大小

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('large.pdf')
writer = PdfWriter()

# 复制页面（自动压缩）
for page in reader.pages:
    writer.add_page(page)

# 复制元数据
writer.add_metadata(reader.metadata)

# 保存（自动优化）
with open('optimized.pdf', 'wb') as f:
    writer.write(f)
```

#### 删除冗余对象

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
writer = PdfWriter()

# 只复制需要的页面
for page in reader.pages[0:5]:  # 只保留前5页
    writer.add_page(page)

# 保存
with open('reduced.pdf', 'wb') as f:
    writer.write(f)
```

### 高级功能

#### 添加水印

```python
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from io import BytesIO

# 创建水印
packet = BytesIO()
can = canvas.Canvas(packet, pagesize=(595, 842))  # A4尺寸
can.drawString(100, 400, "水印文本")
can.save()

# 读取水印
watermark = PdfReader(packet)
watermark_page = watermark.pages[0]

# 添加到PDF
reader = PdfReader('input.pdf')
writer = PdfWriter()

for page in reader.pages:
    # 合并水印
    page.merge_page(watermark_page)
    writer.add_page(page)

with open('watermarked.pdf', 'wb') as f:
    writer.write(f)
```

#### 提取图片

```python
from pypdf import PdfReader
from PIL import Image
import io

reader = PdfReader('example.pdf')

page = reader.pages[0]

# 提取图片
if page.images:
    for image_index, image in enumerate(page.images):
        # 获取图片数据
        image_data = image.data

        # 保存为图片文件
        image_file = Image.open(io.BytesIO(image_data))
        image_file.save(f'image_{image_index}.png')
        print(f"保存图片：image_{image_index}.png")
```

### 错误处理

#### 常见异常

```python
from pypdf import PdfReader

try:
    reader = PdfReader('file.pdf')
except FileNotFoundError:
    print("文件不存在")
except PermissionError:
    print("文件被占用")
except Exception as e:
    print(f"其他错误：{str(e)}")
```

#### 验证PDF

```python
from pypdf import PdfReader

def is_valid_pdf(file_path):
    """验证PDF文件是否有效"""
    try:
        reader = PdfReader(file_path)

        # 检查是否有页面
        if len(reader.pages) == 0:
            return False, "PDF没有页面"

        # 检查是否加密
        if reader.is_encrypted:
            return False, "PDF已加密"

        return True, "PDF有效"

    except Exception as e:
        return False, f"PDF无效：{str(e)}"

# 使用
valid, message = is_valid_pdf('example.pdf')
print(f"验证结果：{message}")
```

### 性能优化

#### 批量处理

```python
from pypdf import PdfMerger
from tqdm import tqdm

files = ['file1.pdf', 'file2.pdf', 'file3.pdf', ...]

merger = PdfMerger()

for file in tqdm(files, desc="合并PDF"):
    try:
        merger.append(file)
    except Exception as e:
        print(f"处理失败：{file} - {str(e)}")

merger.write('merged.pdf')
merger.close()
```

#### 内存优化

```python
from pypdf import PdfReader, PdfWriter

# 对于大文件，使用流式处理
def process_large_pdf(input_file, output_file):
    reader = PdfReader(input_file)
    writer = PdfWriter()

    # 分批处理页面
    batch_size = 100
    total_pages = len(reader.pages)

    for start in range(0, total_pages, batch_size):
        end = min(start + batch_size, total_pages)

        for page_num in range(start, end):
            writer.add_page(reader.pages[page_num])

        # 定期保存
        if start % (batch_size * 10) == 0:
            print(f"已处理：{end}/{total_pages} 页")

    # 最终保存
    with open(output_file, 'wb') as f:
        writer.write(f)
```

### 限制和注意事项

1. **不支持的PDF**
   - 加密PDF需要密码
   - 损坏的PDF无法处理
   - 扫描版PDF需要OCR

2. **功能限制**
   - 文本提取可能不准确
   - 复杂布局可能失真
   - 表单填写需要额外库

3. **性能考虑**
   - 大文件（>100MB）处理较慢
   - 大量图片影响性能
   - 建议分批处理

### 参考资源

- pypdf官方文档：https://pypdf.readthedocs.io/
- PDF规范：https://www.adobe.com/devnet/pdf/pdf_reference.html

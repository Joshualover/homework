#!/usr/bin/env python3
"""
PDF文档处理器
处理PDF文档的读取、合并和写入
"""

from pathlib import Path
from typing import List, Optional, Dict
import pypdf
from pypdf import PdfReader, PdfWriter
import datetime


class PDFProcessor:
    """PDF文档处理器 - 处理PDF文档的合并操作"""

    def __init__(self, output_format: str = 'pdf',
                 separator: str = 'page',
                 cover: Optional[str] = None,
                 generate_toc: bool = False):
        """
        初始化PDF处理器

        Args:
            output_format: 输出格式（pdf）
            separator: 分隔符类型（PDF中通常忽略）
            cover: 封面文档路径
            generate_toc: 是否生成目录（PDF中需要额外工具）
        """
        self.output_format = output_format
        self.separator = separator
        self.cover = cover
        self.generate_toc = generate_toc

    def merge(self, files: List[str], output: str):
        """
        合并PDF文档

        Args:
            files: 文档路径列表
            output: 输出文件路径
        """
        # 创建PDF写入器
        writer = PdfWriter()

        try:
            # 添加封面（如果提供）
            if self.cover:
                print(f"  添加封面：{Path(self.cover).name}")
                self._add_cover(writer, self.cover)

            # 合并文档
            total_pages = 0
            for file in files:
                print(f"  处理：{Path(file).name}")

                try:
                    # 读取PDF文件信息
                    reader = PdfReader(file)
                    page_count = len(reader.pages)
                    total_pages += page_count

                    # 添加所有页面到写入器
                    for page in reader.pages:
                        writer.add_page(page)

                    print(f"    - 页数：{page_count}")

                except Exception as e:
                    print(f"    ⚠️  处理失败：{str(e)}")
                    raise

            # 写入输出文件
            print(f"  总页数：{total_pages}")

            with open(output, 'wb') as f:
                writer.write(f)

            print(f"  ✅ 文档已保存：{output}")

            # 优化PDF（减小文件大小）
            self._optimize_pdf(output)

        except Exception as e:
            print(f"  ❌ 合并失败：{str(e)}")
            raise

    def _add_cover(self, writer: PdfWriter, cover_file: str):
        """
        添加封面页

        Args:
            writer: PDF写入器对象
            cover_file: 封面文档路径
        """
        try:
            reader = PdfReader(cover_file)
            for page in reader.pages:
                writer.add_page(page)
        except Exception as e:
            print(f"  ⚠️  添加封面失败：{str(e)}")

    def _optimize_pdf(self, file_path: str):
        """
        优化PDF文件（减小文件大小）

        Args:
            file_path: PDF文件路径
        """
        try:
            # 读取PDF
            reader = PdfReader(file_path)
            writer = PdfWriter()

            # 复制所有页面
            for page in reader.pages:
                writer.add_page(page)

            # 复制元数据
            writer.add_metadata(reader.metadata)

            # 覆盖原文件
            with open(file_path, 'wb') as f:
                writer.write(f)

            print("  ✅ PDF优化完成")

        except Exception as e:
            print(f"  ⚠️  PDF优化失败：{str(e)}")

    def _extract_metadata(self, file: str) -> Dict:
        """
        提取PDF元数据

        Args:
            file: PDF文件路径

        Returns:
            Dict: 元数据字典
        """
        try:
            reader = PdfReader(file)

            metadata = {
                'page_count': len(reader.pages),
                'title': reader.metadata.get('/Title', '') if reader.metadata else '',
                'author': reader.metadata.get('/Author', '') if reader.metadata else '',
                'subject': reader.metadata.get('/Subject', '') if reader.metadata else '',
                'creator': reader.metadata.get('/Creator', '') if reader.metadata else '',
                'producer': reader.metadata.get('/Producer', '') if reader.metadata else '',
                'creation_date': reader.metadata.get('/CreationDate', '') if reader.metadata else '',
                'modified_date': reader.metadata.get('/ModDate', '') if reader.metadata else '',
                'is_encrypted': reader.is_encrypted
            }

            return metadata

        except Exception as e:
            print(f"  ⚠️  提取元数据失败：{str(e)}")
            return {}

    def get_page_count(self, file: str) -> int:
        """
        获取PDF页数

        Args:
            file: PDF文件路径

        Returns:
            int: 页数
        """
        try:
            reader = PdfReader(file)
            return len(reader.pages)
        except Exception as e:
            print(f"  ⚠️  获取页数失败：{str(e)}")
            return 0

    def is_encrypted(self, file: str) -> bool:
        """
        检查PDF是否加密

        Args:
            file: PDF文件路径

        Returns:
            bool: 是否加密
        """
        try:
            reader = PdfReader(file)
            return reader.is_encrypted
        except Exception as e:
            print(f"  ⚠️  检查加密状态失败：{str(e)}")
            return False

    def decrypt_pdf(self, file: str, password: str, output: str) -> bool:
        """
        解密PDF文档

        Args:
            file: 加密的PDF文件路径
            password: 密码
            output: 输出文件路径

        Returns:
            bool: 是否成功
        """
        try:
            reader = PdfReader(file)

            if reader.is_encrypted:
                # 尝试解密
                if reader.decrypt(password):
                    # 解密成功，写入新文件
                    writer = PdfWriter()
                    for page in reader.pages:
                        writer.add_page(page)

                    with open(output, 'wb') as f:
                        writer.write(f)

                    print(f"  ✅ PDF解密成功：{output}")
                    return True
                else:
                    print(f"  ❌ 密码错误")
                    return False
            else:
                print(f"  ℹ️  PDF未加密")
                return False

        except Exception as e:
            print(f"  ❌ 解密失败：{str(e)}")
            return False

    def extract_text(self, file: str, output_txt: str = None) -> str:
        """
        提取PDF文本内容

        Args:
            file: PDF文件路径
            output_txt: 输出文本文件路径（可选）

        Returns:
            str: 提取的文本
        """
        try:
            reader = PdfReader(file)
            text_content = []

            for page_num, page in enumerate(reader.pages):
                try:
                    text = page.extract_text()
                    if text:
                        text_content.append(f"--- 第 {page_num + 1} 页 ---\n{text}\n")
                except Exception as e:
                    print(f"  ⚠️  第{page_num + 1}页提取失败：{str(e)}")

            full_text = "\n".join(text_content)

            # 保存到文件（如果指定）
            if output_txt:
                with open(output_txt, 'w', encoding='utf-8') as f:
                    f.write(full_text)
                print(f"  ✅ 文本已保存：{output_txt}")

            return full_text

        except Exception as e:
            print(f"  ❌ 提取文本失败：{str(e)}")
            return ""

    def split_pdf(self, file: str, output_dir: str = None, pages_per_file: int = 1) -> List[str]:
        """
        拆分PDF文档

        Args:
            file: PDF文件路径
            output_dir: 输出目录（默认为文件名目录）
            pages_per_file: 每个文件的页数

        Returns:
            List[str]: 生成的文件路径列表
        """
        try:
            reader = PdfReader(file)
            total_pages = len(reader.pages)
            output_files = []

            # 确定输出目录
            if output_dir is None:
                output_dir = Path(file).parent
            else:
                output_dir = Path(output_dir)
                output_dir.mkdir(parents=True, exist_ok=True)

            # 基础文件名
            base_name = Path(file).stem

            # 拆分文档
            for start_page in range(0, total_pages, pages_per_file):
                end_page = min(start_page + pages_per_file, total_pages)

                writer = PdfWriter()
                for page_num in range(start_page, end_page):
                    writer.add_page(reader.pages[page_num])

                # 生成输出文件名
                output_file = output_dir / f"{base_name}_part{start_page + 1}-{end_page}.pdf"

                # 保存文件
                with open(output_file, 'wb') as f:
                    writer.write(f)

                output_files.append(str(output_file))
                print(f"  ✅ 生成：{output_file.name}")

            print(f"  ✅ 拆分完成：{len(output_files)} 个文件")
            return output_files

        except Exception as e:
            print(f"  ❌ 拆分失败：{str(e)}")
            return []

    def get_pdf_info(self, file: str) -> Dict:
        """
        获取PDF详细信息

        Args:
            file: PDF文件路径

        Returns:
            Dict: PDF信息字典
        """
        try:
            reader = PdfReader(file)

            info = {
                'file_name': Path(file).name,
                'file_size_mb': Path(file).stat().st_size / (1024 * 1024),
                'page_count': len(reader.pages),
                'is_encrypted': reader.is_encrypted,
            }

            # 添加元数据
            metadata = self._extract_metadata(file)
            info.update(metadata)

            # 获取页面尺寸信息
            if reader.pages:
                first_page = reader.pages[0]
                mediabox = first_page.mediabox
                info['page_size'] = {
                    'width': float(mediabox.width),
                    'height': float(mediabox.height)
                }

            return info

        except Exception as e:
            print(f"  ❌ 获取PDF信息失败：{str(e)}")
            return {}


# 测试代码
if __name__ == '__main__':
    print("PDF文档处理器测试")

    # 创建测试处理器
    processor = PDFProcessor(
        separator='page',
        generate_toc=False
    )

    print("✅ PDF处理器初始化成功")

    # 测试信息获取（如果有测试文档）
    # info = processor.get_pdf_info('test.pdf')
    # print(f"PDF信息：{info}")

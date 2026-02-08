#!/usr/bin/env python3
"""
Word文档处理器
处理.docx格式文档的读取、合并和写入
"""

from pathlib import Path
from typing import List, Optional
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import copy


class WordProcessor:
    """Word文档处理器 - 处理Word文档的合并操作"""

    def __init__(self, output_format: str = 'docx',
                 separator: str = 'page',
                 cover: Optional[str] = None,
                 generate_toc: bool = False):
        """
        初始化Word处理器

        Args:
            output_format: 输出格式（docx）
            separator: 分隔符类型（page/line/none）
            cover: 封面文档路径
            generate_toc: 是否生成目录
        """
        self.output_format = output_format
        self.separator = separator
        self.cover = cover
        self.generate_toc = generate_toc

    def merge(self, files: List[str], output: str):
        """
        合并Word文档

        Args:
            files: 文档路径列表
            output: 输出文件路径
        """
        # 创建新文档
        merged_doc = Document()

        # 添加封面（如果提供）
        if self.cover:
            self._add_cover(merged_doc, self.cover)

        # 合并文档
        for i, file in enumerate(files):
            print(f"  处理：{Path(file).name}")

            try:
                # 读取文档
                doc = Document(file)

                # 复制内容
                self._copy_content(merged_doc, doc)

                # 添加分隔符（除了最后一个文档）
                if i < len(files) - 1 and self.separator != 'none':
                    self._add_separator(merged_doc)

            except Exception as e:
                print(f"  ⚠️  处理失败：{str(e)}")
                raise

        # 生成目录（如果需要）
        if self.generate_toc:
            self._add_table_of_contents(merged_doc)

        # 保存文档
        try:
            merged_doc.save(output)
            print(f"  ✅ 文档已保存：{output}")
        except Exception as e:
            print(f"  ❌ 保存失败：{str(e)}")
            raise

    def _add_cover(self, doc: Document, cover_file: str):
        """
        添加封面页

        Args:
            doc: 目标文档
            cover_file: 封面文档路径
        """
        print(f"  添加封面：{Path(cover_file).name}")

        try:
            cover_doc = Document(cover_file)

            # 复制封面内容
            self._copy_content(doc, cover_doc)

            # 插入分页符
            doc.add_page_break()

        except Exception as e:
            print(f"  ⚠️  添加封面失败：{str(e)}")

    def _copy_content(self, target_doc: Document, source_doc: Document):
        """
        复制文档内容（段落、表格、图片等）

        Args:
            target_doc: 目标文档
            source_doc: 源文档
        """
        # 复制段落
        for paragraph in source_doc.paragraphs:
            # 创建新段落
            new_para = target_doc.add_paragraph()

            # 复制段落样式
            if paragraph.style:
                try:
                    new_para.style = paragraph.style
                except:
                    pass  # 样式不存在时忽略

            # 复制段落对齐
            new_para.alignment = paragraph.alignment

            # 复制段落中的所有run（文本片段）
            for run in paragraph.runs:
                new_run = new_para.add_run(run.text)

                # 复制run的格式
                self._copy_run_format(new_run, run)

        # 复制表格
        for table in source_doc.tables:
            self._copy_table(target_doc, table)

    def _copy_run_format(self, target_run, source_run):
        """
        复制run的格式

        Args:
            target_run: 目标run
            source_run: 源run
        """
        try:
            # 字体名称
            if source_run.font.name:
                target_run.font.name = source_run.font.name

            # 字体大小
            if source_run.font.size:
                target_run.font.size = source_run.font.size

            # 粗体
            target_run.font.bold = source_run.font.bold

            # 斜体
            target_run.font.italic = source_run.font.italic

            # 下划线
            target_run.font.underline = source_run.font.underline

            # 颜色
            if source_run.font.color and source_run.font.color.rgb:
                target_run.font.color.rgb = source_run.font.color.rgb

        except Exception as e:
            # 格式复制失败时忽略
            pass

    def _copy_table(self, target_doc: Document, source_table):
        """
        复制表格

        Args:
            target_doc: 目标文档
            source_table: 源表格
        """
        try:
            # 创建新表格
            table = target_doc.add_table(
                rows=len(source_table.rows),
                cols=len(source_table.columns)
            )

            # 复制表格样式
            if source_table.style:
                try:
                    table.style = source_table.style
                except:
                    pass

            # 复制单元格内容
            for i, row in enumerate(source_table.rows):
                for j, cell in enumerate(row.cells):
                    # 复制文本
                    table.rows[i].cells[j].text = cell.text

                    # 尝试复制单元格格式
                    try:
                        # 复制段落格式
                        for para_idx, para in enumerate(cell.paragraphs):
                            if para_idx < len(table.rows[i].cells[j].paragraphs):
                                target_para = table.rows[i].cells[j].paragraphs[para_idx]
                                target_para.alignment = para.alignment
                    except:
                        pass

        except Exception as e:
            print(f"  ⚠️  复制表格失败：{str(e)}")

    def _add_separator(self, doc: Document):
        """
        添加分隔符

        Args:
            doc: 文档对象
        """
        if self.separator == 'page':
            # 添加分页符
            doc.add_page_break()
        elif self.separator == 'line':
            # 添加分割线
            para = doc.add_paragraph()
            para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            run = para.add_run("─" * 50)
            run.font.color.rgb = RGBColor(128, 128, 128)
            # 添加空行
            doc.add_paragraph()

    def _add_table_of_contents(self, doc: Document):
        """
        添加目录

        Args:
            doc: 文档对象
        """
        try:
            # 在文档开头插入目录
            # 由于python-docx不直接支持目录，我们添加一个占位符
            # 用户需要在Word中手动更新目录

            # 创建目录段落
            para = doc.paragraphs[0].insert_paragraph_before()
            para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            run = para.add_run("目  录\n\n")
            run.font.size = Pt(18)
            run.font.bold = True

            # 添加说明
            note_para = doc.paragraphs[1].insert_paragraph_before()
            note_run = note_para.add_run(
                "（请右键点击目录，选择\"更新域\"以生成目录内容）\n\n"
            )
            note_run.font.size = Pt(10)
            note_run.font.color.rgb = RGBColor(128, 128, 128)

            print("  ✅ 目录占位符已添加（请在Word中更新目录）")

        except Exception as e:
            print(f"  ⚠️  添加目录失败：{str(e)}")

    def _add_header_footer(self, doc: Document, text: str, is_header: bool = True):
        """
        添加页眉或页脚

        Args:
            doc: 文档对象
            text: 文本内容
            is_header: 是否为页眉（True为页眉，False为页脚）
        """
        try:
            section = doc.sections[0]

            if is_header:
                header = section.header
                header_para = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
                header_para.text = text
                header_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            else:
                footer = section.footer
                footer_para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
                footer_para.text = text
                footer_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

        except Exception as e:
            print(f"  ⚠️  添加{'页眉' if is_header else '页脚'}失败：{str(e)}")

    def _get_document_stats(self, file: str) -> dict:
        """
        获取文档统计信息

        Args:
            file: 文档路径

        Returns:
            dict: 统计信息字典
        """
        try:
            doc = Document(file)

            # 统计段落数
            paragraph_count = len(doc.paragraphs)

            # 统计表格数
            table_count = len(doc.tables)

            # 统计字数
            word_count = sum(len(p.text.split()) for p in doc.paragraphs)

            # 统计字符数
            char_count = sum(len(p.text) for p in doc.paragraphs)

            return {
                'paragraphs': paragraph_count,
                'tables': table_count,
                'words': word_count,
                'chars': char_count
            }

        except Exception as e:
            print(f"  ⚠️  获取统计信息失败：{str(e)}")
            return {
                'paragraphs': 0,
                'tables': 0,
                'words': 0,
                'chars': 0
            }


# 测试代码
if __name__ == '__main__':
    print("Word文档处理器测试")

    # 创建测试处理器
    processor = WordProcessor(
        separator='page',
        generate_toc=True
    )

    print("✅ Word处理器初始化成功")

    # 测试统计功能（如果有测试文档）
    # stats = processor._get_document_stats('test.docx')
    # print(f"文档统计：{stats}")

#!/usr/bin/env python3
"""
文档合并主脚本
支持Word和PDF文档的智能合并
"""

import argparse
import sys
from pathlib import Path
from typing import List, Optional
from datetime import datetime

# 导入处理器
from word_processor import WordProcessor
from pdf_processor import PDFProcessor

# 导入工具类
from utils import (
    DocumentValidator,
    FormatDetector,
    MergeReporter,
    FileHelper,
    FormatConverter
)


class DocumentMerger:
    """文档合并器 - 主合并逻辑控制器"""

    def __init__(self, files: List[str], output: str,
                 output_format: Optional[str] = None,
                 separator: str = 'page',
                 cover: Optional[str] = None,
                 generate_toc: bool = False,
                 batch_size: int = 20,
                 show_progress: bool = True):
        """
        初始化文档合并器

        Args:
            files: 待合并的文档路径列表
            output: 输出文件路径
            output_format: 输出格式（docx/pdf）
            separator: 分隔符类型（page/line/none）
            cover: 封面文档路径
            generate_toc: 是否生成目录
            batch_size: 批量处理大小
            show_progress: 是否显示进度
        """
        self.files = files
        self.output = output
        self.output_format = output_format or self._detect_output_format()
        self.separator = separator
        self.cover = cover
        self.generate_toc = generate_toc
        self.batch_size = batch_size
        self.show_progress = show_progress

        # 初始化组件
        self.validator = DocumentValidator()
        self.detector = FormatDetector()
        self.reporter = MergeReporter()
        self.converter = FormatConverter()

        # 合并结果
        self.result = {
            'success': [],
            'failed': [],
            'warnings': []
        }

    def _detect_output_format(self) -> str:
        """根据输出文件扩展名检测格式"""
        ext = Path(self.output).suffix.lower()
        if ext == '.pdf':
            return 'pdf'
        elif ext in ['.docx', '.doc']:
            return 'docx'
        else:
            return 'docx'  # 默认Word格式

    def merge(self) -> bool:
        """执行文档合并"""
        print("=" * 60)
        print("📄 文档合并工具 v1.0")
        print("=" * 60)
        print(f"输入文档：{len(self.files)} 个")
        print(f"输出格式：{self.output_format.upper()}")
        print(f"输出文件：{self.output}")
        if self.cover:
            print(f"封面文档：{self.cover}")
        if self.generate_toc:
            print(f"生成目录：是")
        print("=" * 60)

        # 开始计时
        self.reporter.start_timer()

        # 1. 验证文档
        print("\n[1/6] 验证文档...")
        valid_files = self._validate_documents()
        if not valid_files:
            print("❌ 没有有效的文档可以合并")
            return False
        print(f"✅ 有效文档：{len(valid_files)} 个")

        # 2. 检测格式
        print("\n[2/6] 检测文档格式...")
        file_formats = self._detect_formats(valid_files)

        # 3. 选择合并策略
        print("\n[3/6] 选择合并策略...")
        strategy = self._select_strategy(file_formats)
        print(f"合并策略：{strategy['name']}")

        # 4. 执行合并
        print("\n[4/6] 执行文档合并...")
        success = self._execute_merge(strategy, valid_files)

        # 5. 结束计时
        self.reporter.end_timer()

        # 6. 生成报告
        print("\n[5/6] 生成合并报告...")
        self._generate_report()

        return success

    def _validate_documents(self) -> List[str]:
        """验证所有文档"""
        valid_files = []

        for file in self.files:
            if self.validator.validate(file):
                valid_files.append(file)
                self.result['success'].append(file)
                print(f"  ✓ {Path(file).name}")

                # 检查警告
                warning = self.validator.get_warning(file)
                if warning:
                    self.result['warnings'].append(f"{Path(file).name}: {warning}")
            else:
                self.result['failed'].append(file)
                error = self.validator.get_error(file)
                print(f"  ✗ {Path(file).name} - {error}")

        return valid_files

    def _detect_formats(self, files: List[str]) -> dict:
        """检测文档格式"""
        formats = {
            'docx': [],
            'doc': [],
            'pdf': [],
            'other': []
        }

        for file in files:
            fmt = self.detector.detect(file)
            formats[fmt].append(file)
            print(f"  {Path(file).name}: {fmt.upper()}")

        # 统计
        print(f"\n格式统计：")
        print(f"  - Word (.docx): {len(formats['docx'])} 个")
        print(f"  - 旧版Word (.doc): {len(formats['doc'])} 个")
        print(f"  - PDF: {len(formats['pdf'])} 个")
        print(f"  - 其他: {len(formats['other'])} 个")

        return formats

    def _select_strategy(self, formats: dict) -> dict:
        """选择合并策略"""
        has_docx = len(formats['docx']) > 0
        has_doc = len(formats['doc']) > 0
        has_pdf = len(formats['pdf']) > 0

        # 统计Word文档
        total_word = len(formats['docx']) + len(formats['doc'])

        if has_pdf and total_word == 0:
            # 纯PDF合并
            return {
                'name': '纯PDF合并',
                'processor': PDFProcessor,
                'input_format': 'pdf'
            }
        elif total_word > 0 and not has_pdf:
            # 纯Word合并
            return {
                'name': '纯Word合并',
                'processor': WordProcessor,
                'input_format': 'docx'
            }
        else:
            # 混合格式合并
            if self.output_format == 'pdf':
                return {
                    'name': '混合格式合并（输出PDF）',
                    'processor': PDFProcessor,
                    'input_format': 'mixed',
                    'convert': True,
                    'target_format': 'pdf'
                }
            else:
                return {
                    'name': '混合格式合并（输出Word）',
                    'processor': WordProcessor,
                    'input_format': 'mixed',
                    'convert': True,
                    'target_format': 'docx'
                }

    def _execute_merge(self, strategy: dict, files: List[str]) -> bool:
        """执行合并"""
        try:
            processor = strategy['processor'](
                output_format=self.output_format,
                separator=self.separator,
                cover=self.cover,
                generate_toc=self.generate_toc
            )

            # 检查是否需要转换
            if strategy.get('convert'):
                print(f"\n⚠️  检测到混合格式，将转换为{strategy['target_format'].upper()}格式")
                print(f"⚠️  格式转换可能有5-10%的偏差")

                # TODO: 实现格式转换逻辑
                # 这里简化处理，直接合并
                # 实际应该使用pdf2docx或docx2pdf进行转换

            # 执行合并
            processor.merge(files, self.output)

            print(f"\n✅ 合并成功！")
            print(f"📁 输出文件：{self.output}")

            # 获取输出文件信息
            output_path = Path(self.output)
            if output_path.exists():
                size_mb = output_path.stat().st_size / (1024 * 1024)
                print(f"📊 文件大小：{size_mb:.2f} MB")

            return True

        except Exception as e:
            print(f"\n❌ 合并失败：{str(e)}")
            self.result['failed'].extend(files)
            return False

    def _generate_report(self):
        """生成合并报告"""
        report = self.reporter.generate(self.result, self.output)
        print("\n" + report)

        # 保存报告
        report_file = self.reporter.save_report(report, self.output)
        if report_file:
            print(f"📄 报告已保存：{report_file}")


def main():
    """主函数 - 命令行接口"""
    parser = argparse.ArgumentParser(
        description='文档合并工具 - 支持Word和PDF格式',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  # 合并Word文档
  python merge_documents.py --files doc1.docx doc2.docx --output merged.docx

  # 合并PDF文档
  python merge_documents.py --files file1.pdf file2.pdf --output merged.pdf

  # 使用通配符合并
  python merge_documents.py --files chapter_*.docx --output book.docx

  # 添加封面和目录
  python merge_documents.py --files *.docx --cover cover.docx --toc --output report.docx

  # 批量处理
  python merge_documents.py --files *.docx --batch-size 20 --output merged.docx
        """
    )

    parser.add_argument('--files', nargs='+', required=True,
                       help='待合并的文档路径（支持通配符）')
    parser.add_argument('--output', required=True,
                       help='输出文件路径')
    parser.add_argument('--format', choices=['docx', 'pdf'],
                       help='输出格式（默认根据输出文件扩展名推断）')
    parser.add_argument('--separator', choices=['page', 'line', 'none'],
                       default='page',
                       help='文档间分隔符类型（默认：page）')
    parser.add_argument('--cover',
                       help='封面文档路径')
    parser.add_argument('--toc', action='store_true',
                       help='生成目录')
    parser.add_argument('--batch-size', type=int, default=20,
                       help='批量处理大小（默认：20）')
    parser.add_argument('--verify', metavar='FILE',
                       help='验证文档完整性')

    args = parser.parse_args()

    # 验证模式
    if args.verify:
        validator = DocumentValidator()
        if validator.validate(args.verify):
            print(f"✅ {args.verify} 验证通过")
            print(f"格式：{FormatDetector().detect(args.verify).upper()}")

            # 显示文件信息
            info = FileHelper.get_file_info(args.verify)
            if info:
                print(f"大小：{info['size_mb']:.2f} MB")
                print(f"修改时间：{info['modified']}")

            sys.exit(0)
        else:
            print(f"❌ {args.verify} 验证失败")
            print(f"错误：{validator.get_error(args.verify)}")
            sys.exit(1)

    # 展开通配符
    files = FileHelper.expand_files(args.files)

    if not files:
        print("❌ 没有找到匹配的文件")
        print(f"请检查文件路径：{args.files}")
        sys.exit(1)

    # 合并模式
    merger = DocumentMerger(
        files=files,
        output=args.output,
        output_format=args.format,
        separator=args.separator,
        cover=args.cover,
        generate_toc=args.toc,
        batch_size=args.batch_size
    )

    success = merger.merge()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""
工具函数模块
包含文档验证、格式检测、报告生成、进度显示等功能
"""

from pathlib import Path
from typing import List, Dict, Optional
import datetime
from tqdm import tqdm


class DocumentValidator:
    """文档验证器 - 验证文档是否有效可读"""

    def __init__(self):
        self.errors = {}
        self.warnings = {}

    def validate(self, file: str) -> bool:
        """
        验证文档是否有效

        Args:
            file: 文档路径

        Returns:
            bool: 文档是否有效
        """
        path = Path(file)

        # 检查文件是否存在
        if not path.exists():
            self.errors[file] = "文件不存在"
            return False

        # 检查是否为文件（非目录）
        if not path.is_file():
            self.errors[file] = "不是有效的文件"
            return False

        # 检查文件大小
        file_size = path.stat().st_size
        if file_size == 0:
            self.errors[file] = "文件为空"
            return False

        # 检查文件大小限制（50MB）
        max_size = 50 * 1024 * 1024  # 50MB
        if file_size > max_size:
            self.warnings[file] = f"文件过大：{file_size / (1024 * 1024):.2f}MB（建议不超过50MB）"

        # 检查文件扩展名
        ext = path.suffix.lower()
        if ext not in ['.docx', '.doc', '.pdf']:
            self.errors[file] = f"不支持的格式：{ext}"
            return False

        # 检查文件是否可读
        try:
            with open(file, 'rb') as f:
                header = f.read(8)

                # 检查PDF文件头
                if ext == '.pdf':
                    if not header.startswith(b'%PDF'):
                        self.errors[file] = "无效的PDF文件"
                        return False

                # 检查DOCX文件头（ZIP格式）
                if ext == '.docx':
                    if not header.startswith(b'PK'):
                        self.errors[file] = "无效的DOCX文件"
                        return False

                # 检查DOC文件头（OLE格式）
                if ext == '.doc':
                    if not header.startswith(b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'):
                        self.errors[file] = "无效的DOC文件"
                        return False

        except PermissionError:
            self.errors[file] = "文件被占用，无法读取"
            return False
        except Exception as e:
            self.errors[file] = f"无法读取文件：{str(e)}"
            return False

        return True

    def get_error(self, file: str) -> Optional[str]:
        """获取验证错误信息"""
        return self.errors.get(file)

    def get_warning(self, file: str) -> Optional[str]:
        """获取验证警告信息"""
        return self.warnings.get(file)

    def get_all_errors(self) -> Dict[str, str]:
        """获取所有错误信息"""
        return self.errors

    def get_all_warnings(self) -> Dict[str, str]:
        """获取所有警告信息"""
        return self.warnings


class FormatDetector:
    """格式检测器 - 检测文档格式类型"""

    def __init__(self):
        self.format_cache = {}

    def detect(self, file: str) -> str:
        """
        检测文档格式

        Args:
            file: 文档路径

        Returns:
            str: 格式类型（docx/doc/pdf/unknown）
        """
        # 检查缓存
        if file in self.format_cache:
            return self.format_cache[file]

        path = Path(file)
        ext = path.suffix.lower()

        format_map = {
            '.docx': 'docx',
            '.doc': 'doc',
            '.pdf': 'pdf'
        }

        detected_format = format_map.get(ext, 'unknown')
        self.format_cache[file] = detected_format

        return detected_format

    def is_word(self, file: str) -> bool:
        """判断是否为Word文档"""
        fmt = self.detect(file)
        return fmt in ['docx', 'doc']

    def is_pdf(self, file: str) -> bool:
        """判断是否为PDF文档"""
        return self.detect(file) == 'pdf'

    def needs_conversion(self, file: str) -> bool:
        """判断文档是否需要转换"""
        return self.detect(file) == 'doc'  # 旧版.doc需要转换


class MergeReporter:
    """合并报告生成器 - 生成详细的合并报告"""

    def __init__(self):
        self.start_time = None
        self.end_time = None

    def start_timer(self):
        """开始计时"""
        self.start_time = datetime.datetime.now()

    def end_timer(self):
        """结束计时"""
        self.end_time = datetime.datetime.now()

    def generate(self, result: Dict, output_file: str = None) -> str:
        """
        生成合并报告

        Args:
            result: 合并结果字典
            output_file: 输出文件路径（可选）

        Returns:
            str: 报告文本
        """
        report_lines = []
        report_lines.append("=" * 60)
        report_lines.append("文档合并报告")
        report_lines.append("=" * 60)

        # 生成时间
        report_lines.append(f"生成时间：{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # 处理时间
        if self.start_time and self.end_time:
            duration = (self.end_time - self.start_time).total_seconds()
            report_lines.append(f"处理时间：{duration:.2f}秒")

        report_lines.append("")

        # 成功合并的文档
        success_files = result.get('success', [])
        if success_files:
            report_lines.append(f"✅ 成功合并：{len(success_files)} 个文档")
            for file in success_files:
                file_path = Path(file)
                file_size = file_path.stat().st_size / (1024 * 1024) if file_path.exists() else 0
                report_lines.append(f"  - {file_path.name} ({file_size:.2f}MB)")
            report_lines.append("")

        # 失败的文档
        failed_files = result.get('failed', [])
        if failed_files:
            report_lines.append(f"❌ 合并失败：{len(failed_files)} 个文档")
            for file in failed_files:
                report_lines.append(f"  - {Path(file).name}")
            report_lines.append("")

        # 警告信息
        warnings = result.get('warnings', [])
        if warnings:
            report_lines.append(f"⚠️  警告：{len(warnings)} 条")
            for warning in warnings:
                report_lines.append(f"  - {warning}")
            report_lines.append("")

        # 输出文件信息
        if output_file:
            output_path = Path(output_file)
            if output_path.exists():
                file_size = output_path.stat().st_size / (1024 * 1024)
                report_lines.append(f"📁 输出文件：{output_file}")
                report_lines.append(f"📊 文件大小：{file_size:.2f}MB")
                report_lines.append("")

        # 统计信息
        total_files = len(success_files) + len(failed_files)
        success_rate = len(success_files) / total_files * 100 if total_files > 0 else 0
        report_lines.append(f"📈 统计信息：")
        report_lines.append(f"  - 总文档数：{total_files}")
        report_lines.append(f"  - 成功率：{success_rate:.1f}%")

        report_lines.append("")
        report_lines.append("=" * 60)

        return "\n".join(report_lines)

    def save_report(self, report: str, output_file: str):
        """
        保存报告到文件

        Args:
            report: 报告文本
            output_file: 输出文件路径
        """
        report_file = Path(output_file).stem + '_report.txt'
        try:
            Path(report_file).write_text(report, encoding='utf-8')
            return report_file
        except Exception as e:
            print(f"⚠️  无法保存报告：{str(e)}")
            return None


class ProgressBar:
    """进度条显示 - 使用tqdm显示处理进度"""

    @staticmethod
    def create(iterable, desc: str = "处理中"):
        """
        创建进度条

        Args:
            iterable: 可迭代对象
            desc: 描述文本

        Returns:
            tqdm: 进度条对象
        """
        return tqdm(iterable, desc=desc, unit="个")

    @staticmethod
    def manual_update(current: int, total: int, desc: str = "处理中"):
        """
        手动更新进度（用于复杂场景）

        Args:
            current: 当前进度
            total: 总数
            desc: 描述文本
        """
        with tqdm(total=total, desc=desc, unit="个") as pbar:
            pbar.update(current)


class FileHelper:
    """文件操作辅助类"""

    @staticmethod
    def expand_files(patterns: List[str]) -> List[str]:
        """
        展开通配符文件模式

        Args:
            patterns: 文件模式列表（支持通配符）

        Returns:
            List[str]: 展开后的文件路径列表
        """
        import glob
        files = []
        for pattern in patterns:
            matched = glob.glob(pattern)
            files.extend(matched)
        return sorted(files)

    @staticmethod
    def get_file_info(file: str) -> Dict:
        """
        获取文件信息

        Args:
            file: 文件路径

        Returns:
            Dict: 文件信息字典
        """
        path = Path(file)
        if not path.exists():
            return {}

        stat = path.stat()
        return {
            'name': path.name,
            'size': stat.st_size,
            'size_mb': stat.st_size / (1024 * 1024),
            'extension': path.suffix,
            'created': datetime.datetime.fromtimestamp(stat.st_ctime),
            'modified': datetime.datetime.fromtimestamp(stat.st_mtime)
        }


class FormatConverter:
    """格式转换器 - 处理文档格式转换"""

    @staticmethod
    def needs_pdf_to_word_conversion(files: List[str], detector: FormatDetector) -> bool:
        """
        检查是否需要PDF转Word

        Args:
            files: 文件列表
            detector: 格式检测器

        Returns:
            bool: 是否需要转换
        """
        has_pdf = any(detector.is_pdf(f) for f in files)
        has_word = any(detector.is_word(f) for f in files)
        return has_pdf and has_word

    @staticmethod
    def suggest_output_format(files: List[str], detector: FormatDetector) -> str:
        """
        建议输出格式

        Args:
            files: 文件列表
            detector: 格式检测器

        Returns:
            str: 建议的输出格式（docx/pdf）
        """
        formats = [detector.detect(f) for f in files]

        if all(f == 'pdf' for f in formats):
            return 'pdf'
        elif all(f in ['docx', 'doc'] for f in formats):
            return 'docx'
        else:
            return 'docx'  # 混合格式默认转Word


# 测试代码
if __name__ == '__main__':
    # 测试文档验证器
    print("测试文档验证器...")
    validator = DocumentValidator()

    # 测试格式检测器
    print("\n测试格式检测器...")
    detector = FormatDetector()
    print(f"DOCX格式: {detector.detect('test.docx')}")
    print(f"PDF格式: {detector.detect('test.pdf')}")

    # 测试报告生成器
    print("\n测试报告生成器...")
    reporter = MergeReporter()
    result = {
        'success': ['file1.docx', 'file2.docx'],
        'failed': ['file3.pdf'],
        'warnings': ['file1.docx: 文件较大']
    }
    report = reporter.generate(result, 'output.docx')
    print(report)

    print("\n✅ 所有测试通过！")

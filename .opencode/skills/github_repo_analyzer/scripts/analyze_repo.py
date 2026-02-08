#!/usr/bin/env python3
"""
GitHub 仓库分析器 - 分析脚本
主分析逻辑，负责解析仓库并生成详细报告
"""

import os
import sys
import re
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from urllib.parse import urlparse


class GitHubRepoAnalyzer:
    """GitHub 仓库分析器"""

    def __init__(self, repo_info: Dict[str, Any], readme_content: str,
                 file_tree: List[Dict], languages: Dict[str, int]):
        """
        初始化分析器

        :param repo_info: 仓库元数据（来自 GitHub API）
        :param readme_content: README.md 内容
        :param file_tree: 文件树结构
        :param languages: 语言统计数据
        """
        self.repo_info = repo_info
        self.readme_content = readme_content
        self.file_tree = file_tree
        self.languages = languages

        # 初始化分析结果
        self.analysis_result = {
            'project_overview': {},
            'tech_stack': {},
            'features': [],
            'usage_guide': {},
            'code_structure': {},
            'dependencies': []
        }

    def analyze(self) -> Dict[str, Any]:
        """
        执行完整分析

        :return: 分析报告字典
        """
        # 1. 分析项目概述
        self._analyze_project_overview()

        # 2. 分析技术栈
        self._analyze_tech_stack()

        # 3. 提取功能特性
        self._extract_features()

        # 4. 提取使用指南
        self._extract_usage_guide()

        # 5. 分析代码结构
        self._analyze_code_structure()

        # 6. 提取依赖信息
        self._extract_dependencies()

        return self.analysis_result

    def _analyze_project_overview(self) -> None:
        """分析项目概述"""
        self.analysis_result['project_overview'] = {
            'name': self.repo_info.get('name', ''),
            'full_name': self.repo_info.get('full_name', ''),
            'description': self.repo_info.get('description', ''),
            'homepage_url': self.repo_info.get('homepage', ''),
            'stars': self.repo_info.get('stargazers_count', 0),
            'forks': self.repo_info.get('forks_count', 0),
            'watchers': self.repo_info.get('watchers_count', 0),
            'open_issues': self.repo_info.get('open_issues_count', 0),
            'created_at': self.repo_info.get('created_at', ''),
            'updated_at': self.repo_info.get('updated_at', ''),
            'license': self._get_license_name(),
            'topics': self.repo_info.get('topics', [])
        }

    def _get_license_name(self) -> str:
        """获取许可证名称"""
        license_info = self.repo_info.get('license')
        if isinstance(license_info, dict):
            return license_info.get('name', 'Unknown')
        return str(license_info) if license_info else 'Not specified'

    def _analyze_tech_stack(self) -> None:
        """分析技术栈"""
        # 计算语言比例
        total_bytes = sum(self.languages.values())
        language_percentages = {
            lang: (bytes_count / total_bytes * 100)
            for lang, bytes_count in self.languages.items()
            if total_bytes > 0
        }

        # 识别主要语言
        primary_language = max(self.languages.keys(),
                               key=lambda x: self.languages[x]) if self.languages else 'Unknown'

        # 识别框架和工具
        frameworks = self._detect_frameworks()
        build_tools = self._detect_build_tools()
        test_frameworks = self._detect_test_frameworks()

        self.analysis_result['tech_stack'] = {
            'primary_language': primary_language,
            'languages': dict(sorted(language_percentages.items(),
                                   key=lambda x: x[1], reverse=True)),
            'frameworks': frameworks,
            'build_tools': build_tools,
            'test_frameworks': test_frameworks
        }

    def _detect_frameworks(self) -> List[str]:
        """检测使用的框架"""
        frameworks = []
        readme_lower = self.readme_content.lower()

        # Web 框架
        patterns = {
            'React': ['react', 'jsx', 'hooks', 'create-react-app'],
            'Vue': ['vue', 'vue.js', 'composition api'],
            'Angular': ['angular', 'angular.js'],
            'Svelte': ['svelte'],
            'Django': ['django'],
            'Flask': ['flask'],
            'FastAPI': ['fastapi'],
            'Express': ['express', 'express.js'],
            'Next.js': ['next.js', 'nextjs'],
            'Nuxt.js': ['nuxt', 'nuxtjs']
        }

        for framework, keywords in patterns.items():
            if any(keyword in readme_lower for keyword in keywords):
                frameworks.append(framework)

        return list(set(frameworks))

    def _detect_build_tools(self) -> List[str]:
        """检测构建工具"""
        build_tools = []
        files = {item['path'] for item in self.file_tree}

        tool_files = {
            'webpack': ['webpack.config.js', 'webpack.config.ts'],
            'rollup': ['rollup.config.js', 'rollup.config.ts'],
            'vite': ['vite.config.js', 'vite.config.ts'],
            'esbuild': ['esbuild.config.js'],
            'parcel': ['.parcelrc'],
            'babel': ['.babelrc', 'babel.config.js'],
            'gulp': ['gulpfile.js'],
            'gradle': ['build.gradle', 'gradlew'],
            'maven': ['pom.xml'],
            'CMake': ['CMakeLists.txt']
        }

        for tool, config_files in tool_files.items():
            if any(config_file in files for config_file in config_files):
                build_tools.append(tool)

        return build_tools

    def _detect_test_frameworks(self) -> List[str]:
        """检测测试框架"""
        test_frameworks = []
        files = {item['path'] for item in self.file_tree}
        readme_lower = self.readme_content.lower()

        # 从文件名检测
        if any(f.startswith('test_') or f.endswith('_test.py') for f in files):
            test_frameworks.append('pytest')

        file_patterns = {
            'jest': ['jest.config.js', 'jest.setup.js'],
            'mocha': ['.mocharc.js'],
            'jasmine': ['jasmine.json'],
            'vitest': ['vitest.config.js'],
            'cypress': ['cypress.json'],
            'unittest': ['unittest.cfg'],
            'go test': ['*_test.go']
        }

        for framework, config_files in file_patterns.items():
            if any(config_file in files for config_file in config_files):
                test_frameworks.append(framework)

        # 从 README 检测
        readme_patterns = {
            'pytest': ['pytest', 'py.test'],
            'jest': ['jest'],
            'junit': ['junit'],
            'testng': ['testng']
        }

        for framework, keywords in readme_patterns.items():
            if any(keyword in readme_lower for keyword in keywords):
                test_frameworks.append(framework)

        return list(set(test_frameworks))

    def _extract_features(self) -> None:
        """从 README 提取功能特性"""
        features = []

        # 查找 Features 章节
        sections = self._extract_sections()
        features_section = None

        for title, content in sections.items():
            if any(keyword in title.lower() for keyword in ['feature', '特性', '功能', 'highlights']):
                features_section = content
                break

        if features_section:
            # 提取列表项
            list_items = re.findall(r'^[-*+]\s+(.+)$', features_section, re.MULTILINE)
            if not list_items:
                # 提取数字列表
                list_items = re.findall(r'^\d+\.\s+(.+)$', features_section, re.MULTILINE)

            features = [item.strip() for item in list_items[:10]]  # 限制数量

        # 如果没有找到 Features 章节，从描述中提取
        if not features and self.repo_info.get('description'):
            desc = self.repo_info['description']
            if len(desc) > 20:
                features.append(desc)

        self.analysis_result['features'] = features

    def _extract_usage_guide(self) -> None:
        """提取使用指南"""
        usage_guide = {
            'installation': '',
            'quick_start': '',
            'configuration': '',
            'api_reference': '',
            'examples': ''
        }

        sections = self._extract_sections()

        # 提取 Installation
        for title, content in sections.items():
            if any(keyword in title.lower() for keyword in ['install', '安装', 'setup']):
                usage_guide['installation'] = content.strip()
                break

        # 提取 Quick Start
        for title, content in sections.items():
            if any(keyword in title.lower() for keyword in ['quick start', '快速开始', 'getting started', 'tutorial']):
                usage_guide['quick_start'] = content.strip()
                break

        # 提取 Configuration
        for title, content in sections.items():
            if any(keyword in title.lower() for keyword in ['config', '配置', 'setup']):
                usage_guide['configuration'] = content.strip()
                break

        # 提取 API Reference（如果存在）
        for title, content in sections.items():
            if any(keyword in title.lower() for keyword in ['api', 'reference', 'document', '文档']):
                usage_guide['api_reference'] = content.strip()
                break

        # 提取 Examples
        code_blocks = re.findall(r'```[\s\S]*?```', self.readme_content)
        if code_blocks:
            usage_guide['examples'] = '\n'.join(code_blocks[:3])  # 限制数量

        self.analysis_result['usage_guide'] = usage_guide

    def _extract_sections(self) -> Dict[str, str]:
        """
        从 README 中提取章节

        :return: 章节标题到内容的映射
        """
        sections = {}

        # 匹配 Markdown 标题
        # 匹配 # 标题到下一个 ## 标题之间的内容
        pattern = r'(^#+\s+(.+?)\n[\s\S]*?)(?=\n#+\s+|$)'
        matches = re.finditer(pattern, self.readme_content, re.MULTILINE)

        for match in matches:
            title = match.group(2).strip()
            content = match.group(1).strip()
            sections[title] = content

        return sections

    def _analyze_code_structure(self) -> None:
        """分析代码结构"""
        code_structure = {
            'root_files': [],
            'core_directories': {},
            'entry_points': [],
            'config_files': []
        }

        # 分类文件
        for item in self.file_tree:
            path = item.get('path', '')
            item_type = item.get('type', '')

            if '/' not in path:  # 根目录文件
                if item_type == 'blob':  # 文件
                    code_structure['root_files'].append(path)

                    # 检测配置文件
                    if any(pattern in path for pattern in [
                        '.json', '.yaml', '.yml', '.toml', '.ini',
                        '.babelrc', '.gitignore', 'Dockerfile'
                    ]):
                        code_structure['config_files'].append(path)

                    # 检测入口文件
                    if path in ['index.js', 'index.ts', 'main.py', 'Cargo.toml', 'go.mod']:
                        code_structure['entry_points'].append(path)

                elif item_type == 'tree':  # 目录
                    # 分析目录内容（通过路径判断重要性）
                    code_structure['core_directories'][path] = {
                        'type': self._classify_directory(path),
                        'importance': self._assess_directory_importance(path)
                    }

        self.analysis_result['code_structure'] = code_structure

    def _classify_directory(self, dirname: str) -> str:
        """
        分类目录用途

        :param dirname: 目录名
        :return: 目录类型
        """
        classifications = {
            'src': 'source code',
            'lib': 'library code',
            'app': 'application code',
            'test': 'tests',
            'tests': 'tests',
            'spec': 'tests',
            'docs': 'documentation',
            'doc': 'documentation',
            'examples': 'examples',
            'demo': 'examples',
            'sample': 'examples',
            'build': 'build output',
            'dist': 'distribution',
            'public': 'static assets',
            'assets': 'static assets',
            'scripts': 'build scripts',
            'tools': 'development tools',
            'config': 'configuration',
            '.github': 'GitHub workflows',
            'benchmark': 'benchmarks',
            'perf': 'performance tests'
        }

        return classifications.get(dirname, 'unknown')

    def _assess_directory_importance(self, dirname: str) -> str:
        """
        评估目录重要性

        :param dirname: 目录名
        :return: 重要性级别（high/medium/low）
        """
        high_importance = {'src', 'lib', 'app', 'core', 'main', 'packages'}
        medium_importance = {'test', 'tests', 'spec', 'docs', 'examples', 'scripts'}

        if dirname in high_importance:
            return 'high'
        elif dirname in medium_importance:
            return 'medium'
        else:
            return 'low'

    def _extract_dependencies(self) -> None:
        """提取依赖信息"""
        dependencies = []

        # 从文件树中查找依赖文件
        dependency_files = {
            'package.json': 'npm/yarn',
            'requirements.txt': 'pip',
            'Pipfile': 'pipenv',
            'pyproject.toml': 'poetry/flit',
            'Cargo.toml': 'cargo',
            'Gemfile': 'bundler',
            'go.mod': 'go modules',
            'composer.json': 'composer',
            'pom.xml': 'maven',
            'build.gradle': 'gradle'
        }

        files = {item['path'] for item in self.file_tree}

        for dep_file, package_manager in dependency_files.items():
            if dep_file in files:
                dependencies.append({
                    'file': dep_file,
                    'package_manager': package_manager,
                    'dependencies': []  # 这里可以进一步解析文件内容
                })

        self.analysis_result['dependencies'] = dependencies


def generate_markdown_report(analysis_result: Dict[str, Any]) -> str:
    """
    生成 Markdown 格式的分析报告

    :param analysis_result: 分析结果字典
    :return: Markdown 格式报告字符串
    """
    overview = analysis_result['project_overview']
    tech_stack = analysis_result['tech_stack']
    usage_guide = analysis_result['usage_guide']
    code_structure = analysis_result['code_structure']

    # 生成 stars 显示
    stars_display = "⭐" * min(overview['stars'] // 1000, 5)

    # 生成语言饼图（文本表示）
    languages_str = ""
    for lang, percentage in tech_stack.get('languages', {}).items():
        bar = "█" * int(percentage / 5)  # 每个块代表 5%
        languages_str += f"\n- {lang}: {percentage:.1f}% {bar}"

    report = f"""# {overview['name']} 仓库分析报告

## 项目概述

**{overview['name']}**

- ⭐ Stars: {overview['stars']:,} {stars_display}
- 🔄 Forks: {overview['forks']:,}
- 👀 Watchers: {overview['watchers']:,}
- 📝 Open Issues: {overview['open_issues']:,}
- 📅 最后更新: {overview['updated_at'][:10]}
- 📄 许可证: {overview['license']}
- 🏷️ 标签: {', '.join(overview['topics']) if overview['topics'] else '无'}

### 项目描述
{overview['description'] or '暂无描述'}

---

## 技术栈

### 主要语言
{languages_str}

### 框架与工具
- **主要框架**: {', '.join(tech_stack.get('frameworks', [])) or '未检测到'}
- **构建工具**: {', '.join(tech_stack.get('build_tools', [])) or '未检测到'}
- **测试框架**: {', '.join(tech_stack.get('test_frameworks', [])) or '未检测到'}

---

## 核心功能

"""

    # 添加功能列表
    if analysis_result.get('features'):
        report += "\n"
        for feature in analysis_result['features']:
            report += f"- {feature}\n"
    else:
        report += "\n暂无功能描述\n"

    # 添加安装指南
    if usage_guide.get('installation'):
        report += f"""
---

## 安装指南

{usage_guide['installation']}
"""

    # 添加快速开始
    if usage_guide.get('quick_start'):
        report += f"""
---

## 快速开始

{usage_guide['quick_start']}
"""

    # 添加代码结构
    report += f"""
---

## 代码结构

### 根目录文件
"""

    if code_structure.get('root_files'):
        for file in code_structure['root_files'][:10]:  # 限制数量
            report += f"- {file}\n"
    else:
        report += "\n暂无文件信息\n"

    # 添加核心目录
    if code_structure.get('core_directories'):
        report += "\n### 核心目录\n\n"
        report += "| 目录 | 类型 | 重要性 |\n"
        report += "|------|------|--------|\n"
        for dirname, info in list(code_structure['core_directories'].items())[:10]:
            report += f"| {dirname} | {info['type']} | {info['importance']} |\n"

    # 添加入口文件
    if code_structure.get('entry_points'):
        report += f"""

### 入口文件
"""
        for entry in code_structure['entry_points']:
            report += f"- {entry}\n"

    report += f"""

---

## 配置信息

### 配置文件
"""

    if code_structure.get('config_files'):
        for config in code_structure['config_files'][:5]:
            report += f"- {config}\n"
    else:
        report += "\n暂无配置文件信息\n"

    # 添加生成时间
    report += f"""

---

*本报告由 GitHub 仓库分析器自动生成于 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""

    return report


if __name__ == '__main__':
    # 示例用法
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

    from fetch_repo_info import GitHubAPIFetcher

    # 获取参数
    if len(sys.argv) < 2:
        print("用法: python analyze_repo.py <github-url>")
        sys.exit(1)

    url = sys.argv[1]

    try:
        # 获取仓库信息
        fetcher = GitHubAPIFetcher()
        repo_info = fetcher.get_repo_info(url)
        readme = fetcher.get_readme(url)
        file_tree = fetcher.get_file_tree(url)
        languages = fetcher.get_languages(url)

        # 分析
        analyzer = GitHubRepoAnalyzer(repo_info, readme, file_tree, languages)
        analysis_result = analyzer.analyze()

        # 生成报告
        report = generate_markdown_report(analysis_result)

        # 输出报告
        print(report)

        # 保存到文件
        repo_name = repo_info.get('name', 'repo')
        output_file = Path(f"{repo_name}_analysis.md")
        output_file.write_text(report, encoding='utf-8')
        print(f"\n✓ 分析报告已保存到: {output_file}")

    except Exception as e:
        print(f"分析失败: {e}")
        sys.exit(1)

#!/usr/bin/env python3
"""
GitHub API 数据获取器
负责与 GitHub API 交互，获取仓库的元数据、README、文件树等信息
"""

import os
import sys
import json
import requests
from typing import Dict, List, Optional, Any, Tuple
from urllib.parse import urlparse


class GitHubAPIFetcher:
    """GitHub API 数据获取器"""

    def __init__(self, token: Optional[str] = None):
        """
        初始化 API 获取器

        :param token: GitHub Personal Access Token（可选）
        """
        self.token = token or os.environ.get('GITHUB_TOKEN')
        self.headers = {
            'Accept': 'application/vnd.github.v3+json',
            'Authorization': f'token {self.token}' if self.token else ''
        }
        self.base_url = 'https://api.github.com'
        self.graphql_url = 'https://api.github.com/graphql'

    def parse_github_url(self, url: str) -> Tuple[str, str]:
        """
        解析 GitHub URL，提取 owner 和 repo

        支持格式：
        - https://github.com/owner/repo
        - https://github.com/owner/repo.git
        - git@github.com:owner/repo.git
        - owner/repo

        :param url: GitHub URL
        :return: (owner, repo) 元组
        """
        # 移除 .git 后缀
        url = url.replace('.git', '')

        # SSH 格式
        if url.startswith('git@github.com:'):
            parts = url.split(':')[1].split('/')
            return parts[0], parts[1]

        # HTTPS URL
        if url.startswith(('https://', 'http://')):
            parsed = urlparse(url)
            path_parts = parsed.path.strip('/').split('/')
            if len(path_parts) >= 2:
                return path_parts[0], path_parts[1]

        # owner/repo 格式
        if '/' in url and ' ' not in url:
            parts = url.split('/')
            return parts[0], parts[1]

        raise ValueError(f"无法解析 GitHub URL: {url}")

    def get_repo_info(self, url: str) -> Dict[str, Any]:
        """
        获取仓库基本信息

        :param url: GitHub URL
        :return: 仓库信息字典
        """
        owner, repo = self.parse_github_url(url)

        print(f"📊 获取仓库信息: {owner}/{repo}")

        api_url = f"{self.base_url}/repos/{owner}/{repo}"

        try:
            response = requests.get(api_url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"获取仓库信息失败: {e}")
            if response.status_code == 401:
                raise ValueError("认证失败，请检查 GITHUB_TOKEN 是否正确")
            elif response.status_code == 404:
                raise ValueError(f"仓库 {owner}/{repo} 不存在或没有访问权限")
            else:
                raise

    def get_readme(self, url: str) -> str:
        """
        获取 README.md 内容

        :param url: GitHub URL
        :return: README 内容字符串
        """
        owner, repo = self.parse_github_url(url)

        print("📄 获取 README...")

        api_url = f"{self.base_url}/repos/{owner}/{repo}/readme"

        try:
            response = requests.get(api_url, headers=self.headers)
            response.raise_for_status()

            # 获取下载 URL
            data = response.json()
            download_url = data.get('download_url')

            if download_url:
                # 下载文件内容
                content_response = requests.get(download_url)
                content_response.raise_for_status()
                return content_response.text
            else:
                # 解码 base64 内容
                import base64
                content = data.get('content', '')
                return base64.b64decode(content).decode('utf-8')

        except requests.exceptions.RequestException as e:
            print(f"获取 README 失败: {e}")
            return "未找到 README.md"

    def get_languages(self, url: str) -> Dict[str, int]:
        """
        获取仓库语言统计

        :param url: GitHub URL
        :return: 语言统计字典 {language: bytes}
        """
        owner, repo = self.parse_github_url(url)

        print("🗣️ 获取语言统计...")

        api_url = f"{self.base_url}/repos/{owner}/{repo}/languages"

        try:
            response = requests.get(api_url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"获取语言统计失败: {e}")
            return {}

    def get_file_tree(self, url: str, max_depth: int = 3) -> List[Dict[str, Any]]:
        """
        获取仓库文件树（递归方式）

        :param url: GitHub URL
        :param max_depth: 最大递归深度
        :return: 文件树列表
        """
        owner, repo = self.parse_github_url(url)

        print("🌲 获取文件树...")

        def fetch_tree(path: str = '', current_depth: int = 0) -> List[Dict[str, Any]]:
            if current_depth >= max_depth:
                return []

            api_url = f"{self.base_url}/repos/{owner}/{repo}/contents/{path}"

            try:
                response = requests.get(api_url, headers=self.headers)
                response.raise_for_status()
                items = response.json()

                # 如果是单个文件，转换为列表
                if isinstance(items, dict):
                    items = [items]

                result = []
                for item in items:
                    if item.get('type') == 'file':
                        result.append({
                            'path': item.get('path'),
                            'type': 'blob',
                            'size': item.get('size', 0)
                        })
                    elif item.get('type') == 'dir':
                        result.append({
                            'path': item.get('path'),
                            'type': 'tree'
                        })

                        # 递归获取子目录
                        if current_depth < max_depth - 1:
                            sub_items = fetch_tree(item.get('path'), current_depth + 1)
                            result.extend(sub_items)

                return result
            except requests.exceptions.RequestException as e:
                print(f"获取路径 {path} 失败: {e}")
                return []

        return fetch_tree()

    def get_contributors(self, url: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取仓库贡献者列表

        :param url: GitHub URL
        :param limit: 返回的贡献者数量限制
        :return: 贡献者列表
        """
        owner, repo = self.parse_github_url(url)

        print("👥 获取贡献者信息...")

        api_url = f"{self.base_url}/repos/{owner}/{repo}/contributors"
        params = {'per_page': limit}

        try:
            response = requests.get(api_url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"获取贡献者信息失败: {e}")
            return []

    def get_latest_releases(self, url: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        获取最新发布版本

        :param url: GitHub URL
        :param limit: 返回的发布版本数量限制
        :return: 发布版本列表
        """
        owner, repo = self.parse_github_url(url)

        print("🚀 获取发布版本...")

        api_url = f"{self.base_url}/repos/{owner}/{repo}/releases"
        params = {'per_page': limit}

        try:
            response = requests.get(api_url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"获取发布版本失败: {e}")
            return []

    def get_file_content(self, url: str, file_path: str) -> str:
        """
        获取指定文件的内容

        :param url: GitHub URL
        :param file_path: 文件路径（如 package.json）
        :return: 文件内容
        """
        owner, repo = self.parse_github_url(url)

        print(f"📦 获取文件: {file_path}")

        api_url = f"{self.base_url}/repos/{owner}/{repo}/contents/{file_path}"

        try:
            response = requests.get(api_url, headers=self.headers)
            response.raise_for_status()

            data = response.json()
            content = data.get('content', '')

            # 解码 base64 内容
            import base64
            return base64.b64decode(content).decode('utf-8')

        except requests.exceptions.RequestException as e:
            print(f"获取文件 {file_path} 失败: {e}")
            return ""

    def check_rate_limit(self) -> Dict[str, Any]:
        """
        检查 API 限制状态

        :return: 限制状态字典
        """
        api_url = f"{self.base_url}/rate_limit"

        try:
            response = requests.get(api_url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"获取限制状态失败: {e}")
            return {}


if __name__ == '__main__':
    # 命令行测试工具
    if len(sys.argv) < 2:
        print("使用示例:")
        print("  python fetch_repo_info.py <github-url> [command]")
        print("\n命令:")
        print("  info      - 获取仓库基本信息")
        print("  readme    - 获取 README")
        print("  languages - 获取语言统计")
        print("  tree      - 获取文件树")
        print("  all       - 获取所有信息（默认）")
        sys.exit(0)

    url = sys.argv[1]
    command = sys.argv[2] if len(sys.argv) > 2 else 'all'

    fetcher = GitHubAPIFetcher()

    try:
        if command == 'info' or command == 'all':
            info = fetcher.get_repo_info(url)
            print("\n=== 仓库信息 ===")
            print(json.dumps(info, indent=2, ensure_ascii=False))

        if command == 'readme' or command == 'all':
            readme = fetcher.get_readme(url)
            print("\n=== README ===")
            print(readme[:1000] + "..." if len(readme) > 1000 else readme)

        if command == 'languages' or command == 'all':
            languages = fetcher.get_languages(url)
            print("\n=== 语言统计 ===")
            print(json.dumps(languages, indent=2, ensure_ascii=False))

        if command == 'tree' or command == 'all':
            tree = fetcher.get_file_tree(url)
            print("\n=== 文件树 ===")
            print(f"共 {len(tree)} 个文件和目录")
            for item in tree[:20]:  # 只显示前 20 个
                print(f"  {item['type']}: {item['path']}")
            if len(tree) > 20:
                print(f"  ... 还有 {len(tree) - 20} 个项")

        print("\n✓ 数据获取完成！")

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        sys.exit(1)

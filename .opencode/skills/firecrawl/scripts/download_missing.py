#!/usr/bin/env python3
"""Download missing tutorial pages."""

import json
import os
import time
import requests
from urllib.parse import unquote

API_BASE = "https://api.firecrawl.dev/v1"
API_KEY = os.environ.get("fc-d66dcf6fb5f14f6aa6152330f4af8918", "fc-d66dcf6fb5f14f6aa6152330f4af8918")
OUTPUT_DIR = r"H:\BK-share\Joshua_Ob\Joshua_Ob\projects\AI-code\claudecode_tutorials"

# Complete URL list from the first map operation (85 URLs)
ALL_URLS = [
    "https://claudecode.tangshuang.net/tutorial",
    "https://claudecode.tangshuang.net/tutorial/1.1%20Claude%20Code%E6%98%AF%E4%BB%80%E4%B9%88",
    "https://claudecode.tangshuang.net/tutorial/1.2%20Claude%20Code%E7%9A%84%E6%A0%B8%E5%BF%83%E4%BC%98%E5%8A%BF",
    "https://claudecode.tangshuang.net/tutorial/1.3%20Claude%20Code%E4%B8%8E%E5%85%B6%E4%BB%96AI%E7%BC%96%E7%A8%8B%E5%B7%A5%E5%85%B7%E7%9A%84%E5%AF%B9%E6%AF%94",
    "https://claudecode.tangshuang.net/tutorial/1.4%20Claude%20Code%E7%9A%84%E5%BA%94%E7%94%A8%E5%9C%BA%E6%99%AF",
    "https://claudecode.tangshuang.net/tutorial/2.1%20%E7%B3%BB%E7%BB%9F%E8%A6%81%E6%B1%82%E4%B8%8E%E7%8E%AF%E5%A2%83%E5%87%86%E5%A4%87",
    "https://claudecode.tangshuang.net/tutorial/2.2%20VS%20Code%E6%8F%92%E4%BB%B6%E5%AE%89%E8%A3%85",
    "https://claudecode.tangshuang.net/tutorial/2.3%20%E5%91%BD%E4%BB%A4%E8%A1%8C%E5%B7%A5%E5%85%B7%E5%AE%89%E8%A3%85",
    "https://claudecode.tangshuang.net/tutorial/2.4%20%E8%B4%A6%E6%88%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E6%8E%88%E6%9D%83",
    "https://claudecode.tangshuang.net/tutorial/2.5%20%E5%9F%BA%E6%9C%AC%E9%85%8D%E7%BD%AE%E9%80%89%E9%A1%B9",
    "https://claudecode.tangshuang.net/tutorial/2.6%20%E8%BF%9E%E6%8E%A5%E6%9C%AC%E5%9C%B0%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83",
    "https://claudecode.tangshuang.net/tutorial/2.7%20%E4%BD%BF%E7%94%A8%E5%9B%BD%E5%86%85%E5%A4%A7%E6%A8%A1%E5%9E%8B",
    "https://claudecode.tangshuang.net/tutorial/2.8%20%E4%BD%BF%E7%94%A8CCR%E7%AD%89%E4%B8%AD%E8%BD%AC%E5%B7%A5%E5%85%B7",
    "https://claudecode.tangshuang.net/tutorial/3.1%20%E7%95%8C%E9%9D%A2%E4%BB%8B%E7%BB%8D%E4%B8%8E%E5%AF%BC%E8%88%AA",
    "https://claudecode.tangshuang.net/tutorial/3.2%20%E5%9F%BA%E6%9C%AC%E5%AF%B9%E8%AF%9D%E4%BA%A4%E4%BA%92",
    "https://claudecode.tangshuang.net/tutorial/3.3%20%E5%9F%BA%E7%A1%80%E4%BB%A3%E7%A0%81%E7%94%9F%E6%88%90",
    "https://claudecode.tangshuang.net/tutorial/3.4%20%E5%9F%BA%E7%A1%80%E4%BB%A3%E7%A0%81%E7%90%86%E8%A7%A3",
    "https://claudecode.tangshuang.net/tutorial/3.5%20%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E4%B8%8E%E4%BC%98%E5%8C%96",
    "https://claudecode.tangshuang.net/tutorial/3.6%20%E5%9F%BA%E7%A1%80%E4%BB%A3%E7%A0%81%E5%8D%8F%E4%BD%9C",
    "https://claudecode.tangshuang.net/tutorial/4.1%20%E5%91%BD%E4%BB%A4%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/4.2%20%E5%91%BD%E4%BB%A4%E5%8F%82%E6%95%B0",
    "https://claudecode.tangshuang.net/tutorial/4.3%20%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%B5%81%E7%A8%8B",
    "https://claudecode.tangshuang.net/tutorial/4.4%20%E5%91%BD%E4%BB%A4%E5%B8%AE%E5%8A%A9%E7%B3%BB%E7%BB%9F",
    "https://claudecode.tangshuang.net/tutorial/4.5%20%E5%91%BD%E4%BB%A4%E7%89%88%E6%9C%AC%E7%AE%A1%E7%90%86",
    "https://claudecode.tangshuang.net/tutorial/5.1%20%60claude%60%20-%20%E5%90%AF%E5%8A%A8%E4%BA%A4%E4%BA%92%E5%BC%8F%20REPL",
    "https://claudecode.tangshuang.net/tutorial/5.2%20%60claude%20%22query%22%60%20-%20%E4%BD%BF%E7%94%A8%E5%88%9D%E5%A7%8B%E6%8F%90%E7%A4%BA%E5%90%AF%E5%8A%A8%20REPL",
    "https://claudecode.tangshuang.net/tutorial/5.5%20%60claude%20-c%60%20-%20%E7%BB%A7%E7%BB%AD%E6%9C%80%E8%BF%91%E7%9A%84%E5%AF%B9%E8%AF%9D",
    "https://claudecode.tangshuang.net/tutorial/6.1%20%60--add-dir%60%20-%20%E6%B7%BB%E5%8A%A0%E9%A2%9D%E5%A4%96%E7%9A%84%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95",
    "https://claudecode.tangshuang.net/tutorial/6.3%20%60--allowedTools%60%20-%20%E5%85%81%E8%AE%B8%E7%9A%84%E5%B7%A5%E5%85%B7%E5%88%97%E8%A1%A8",
    "https://claudecode.tangshuang.net/tutorial/6.6%20%60--system-prompt%60%20-%20%E6%9B%BF%E6%8D%A2%E6%95%B4%E4%B8%AA%E7%B3%BB%E7%BB%9F%E6%8F%90%E7%A4%BA",
    "https://claudecode.tangshuang.net/tutorial/6.12%20%60--verbose%60%20-%20%E5%90%AF%E7%94%A8%E8%AF%A6%E7%BB%86%E6%97%A5%E5%BF%97%E8%AE%B0%E5%BD%95",
    "https://claudecode.tangshuang.net/tutorial/6.14%20--model%20-%20%E8%AE%BE%E7%BD%AE%E4%BC%9A%E8%AF%9D%E6%A8%A1%E5%9E%8B",
    "https://claudecode.tangshuang.net/tutorial/6.19%20--dangerously-skip-permissions%20-%20%E8%B7%B3%E8%BF%87%E6%9D%83%E9%99%90%E6%8F%90%E7%A4%BA",
    "https://claudecode.tangshuang.net/tutorial/7.1%20%2Finit%20-%20%E5%88%9D%E5%A7%8B%E5%8C%96%E5%91%BD%E4%BB%A4",
    "https://claudecode.tangshuang.net/tutorial/7.16%20%2Fhooks%20-%20%E7%AE%A1%E7%90%86%E9%92%A9%E5%AD%90%E9%85%8D%E7%BD%AE",
    "https://claudecode.tangshuang.net/tutorial/7.23%20%2Fpr_comments%20-%20%E6%9F%A5%E7%9C%8B%E6%8B%89%E5%8F%96%E8%AF%B7%E6%B1%82%E8%AF%84%E8%AE%BA",
    "https://claudecode.tangshuang.net/tutorial/7.27%20%2Frewind%20-%20%E5%9B%9E%E9%80%80%E5%AF%B9%E8%AF%9D%E5%92%8C%2F%E6%88%96%E4%BB%A3%E7%A0%81",
    "https://claudecode.tangshuang.net/tutorial/8.1%20%E5%91%BD%E4%BB%A4%E7%BB%84%E5%90%88%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/9.1%20%E9%94%AE%E7%9B%98%E5%BF%AB%E6%8D%B7%E9%94%AE",
    "https://claudecode.tangshuang.net/tutorial/10.1%20%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/11.1%20MCP%20%E5%9F%BA%E6%9C%AC%E6%A6%82%E5%BF%B5",
    "https://claudecode.tangshuang.net/tutorial/12.1%20MCP%20%E5%AE%89%E8%A3%85%E5%87%86%E5%A4%87",
    "https://claudecode.tangshuang.net/tutorial/12.2%20MCP%20%E5%AE%89%E8%A3%85%E8%8C%83%E5%9B%B4",
    "https://claudecode.tangshuang.net/tutorial/13.1%20%E4%BD%BF%E7%94%A8%20MCP%20%E8%B5%84%E6%BA%90",
    "https://claudecode.tangshuang.net/tutorial/13.2%20MCP%20%E6%8F%90%E7%A4%BA%E4%B8%8E%E6%96%9C%E6%9D%A0%E5%91%BD%E4%BB%A4",
    "https://claudecode.tangshuang.net/tutorial/14.1%20Skills%20%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/14.2%20Skills%20%E6%A0%B8%E5%BF%83%E5%8A%9F%E8%83%BD",
    "https://claudecode.tangshuang.net/tutorial/14.3%20Skills%20%E4%B8%8E%E5%85%B6%E4%BB%96%E5%8A%9F%E8%83%BD%E7%9A%84%E5%85%B3%E7%B3%BB",
    "https://claudecode.tangshuang.net/tutorial/14.4%20Skills%20%E5%BA%94%E7%94%A8%E5%9C%BA%E6%99%AF",
    "https://claudecode.tangshuang.net/tutorial/15.1%20Skills%20%E6%89%A7%E8%A1%8C%E6%9C%BA%E5%88%B6",
    "https://claudecode.tangshuang.net/tutorial/15.2%20Skills%20%E5%8F%82%E6%95%B0%E4%B8%8E%E9%85%8D%E7%BD%AE",
    "https://claudecode.tangshuang.net/tutorial/15.3%20Skills%20%E4%B8%8E%E4%B8%BB%E4%BB%A3%E7%90%86%E7%9A%84%E4%BA%A4%E4%BA%92",
    "https://claudecode.tangshuang.net/tutorial/16.1%20%E9%AB%98%E7%BA%A7Skills%E5%BC%80%E5%8F%91",
    "https://claudecode.tangshuang.net/tutorial/17.1%20Skills%20%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA",
    "https://claudecode.tangshuang.net/tutorial/17.2%20Skills%20%E9%A1%B9%E7%9B%AE%E7%BB%93%E6%9E%84",
    "https://claudecode.tangshuang.net/tutorial/17.3%20Skills%20%E6%A0%B8%E5%BF%83%E7%BB%84%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/17.4%20Skills%20%E8%B0%83%E8%AF%95%E6%8A%80%E5%B7%A7",
    "https://claudecode.tangshuang.net/tutorial/17.5%20Skills%20%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B0%83%E8%AF%95",
    "https://claudecode.tangshuang.net/tutorial/18.1%20Skills%20%E4%B8%8E%E5%85%B6%E4%BB%96%E5%8A%9F%E8%83%BD%E9%9B%86%E6%88%90",
    "https://claudecode.tangshuang.net/tutorial/19.1%20%E6%8F%92%E4%BB%B6%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/19.2%20%E5%86%85%E7%BD%AE%E6%8F%92%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/19.3%20%E5%AE%9E%E7%8E%B0%E6%9C%BA%E5%88%B6%E5%AF%B9%E6%AF%94",
    "https://claudecode.tangshuang.net/tutorial/20.1%20%E6%8F%92%E4%BB%B6%E7%B3%BB%E7%BB%9F%E4%BB%8B%E7%BB%8D",
    "https://claudecode.tangshuang.net/tutorial/20.2%20%E6%8F%92%E4%BB%B6%E5%AE%89%E8%A3%85%E6%96%B9%E5%BC%8F",
    "https://claudecode.tangshuang.net/tutorial/20.3%20%E5%AE%89%E8%A3%85%E4%B8%8E%E7%AE%A1%E7%90%86%E6%8F%92%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/21.1%20%E6%8F%92%E4%BB%B6%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA",
    "https://claudecode.tangshuang.net/tutorial/21.2%20%E6%8F%92%E4%BB%B6%E9%85%8D%E7%BD%AE%E6%96%87%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/21.3%20%E6%8F%92%E4%BB%B6%E5%BC%80%E5%8F%91%20API",
    "https://claudecode.tangshuang.net/tutorial/21.4%20%E5%9F%BA%E6%9C%AC%E6%8F%92%E4%BB%B6%E7%A4%BA%E4%BE%8B",
    "https://claudecode.tangshuang.net/tutorial/22.1%20%E5%A4%8D%E6%9D%82%E6%8F%92%E4%BB%B6%E8%AE%BE%E8%AE%A1",
    "https://claudecode.tangshuang.net/tutorial/22.2%20%E6%8F%92%E4%BB%B6%E9%80%9A%E4%BF%A1",
    "https://claudecode.tangshuang.net/tutorial/22.3%20%E6%8F%92%E4%BB%B6%E7%8A%B6%E6%80%81%E7%AE%A1%E7%90%86",
    "https://claudecode.tangshuang.net/tutorial/22.4%20%E6%8F%92%E4%BB%B6%E5%AE%89%E5%85%A8",
    "https://claudecode.tangshuang.net/tutorial/22.5%20%E6%8F%92%E4%BB%B6%E6%B5%8B%E8%AF%95",
    "https://claudecode.tangshuang.net/tutorial/22.6%20%E6%8F%92%E4%BB%B6%E5%8F%91%E5%B8%83",
    "https://claudecode.tangshuang.net/tutorial/22.7%20%E6%8F%92%E4%BB%B6%E7%BB%B4%E6%8A%A4",
    "https://claudecode.tangshuang.net/tutorial/22.8%20%E6%8F%92%E4%BB%B6%E6%80%A7%E8%83%BD%E4%BC%98%E5%8C%96",
    "https://claudecode.tangshuang.net/tutorial/23.1%20%E4%BB%A3%E7%A0%81%E7%94%9F%E6%88%90%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/24.1%20%E4%BB%A3%E7%A0%81%E7%90%86%E8%A7%A3%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/25.1%20%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/25.2%20%E4%BB%A3%E7%A0%81%E9%87%8D%E6%9E%84",
    "https://claudecode.tangshuang.net/tutorial/25.3%20%E4%BB%A3%E7%A0%81%E7%90%86%E8%A7%A3%E4%B8%8E%E5%88%86%E6%9E%90",
    "https://claudecode.tangshuang.net/tutorial/26.1%20%E5%AD%90Agent%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/27.1%20%E9%AB%98%E7%BA%A7%E4%BB%A3%E7%A0%81%E7%94%9F%E6%88%90%E6%8A%80%E5%B7%A7",
    "https://claudecode.tangshuang.net/tutorial/27.2%20%E5%A4%8D%E6%9D%82%E7%B3%BB%E7%BB%9F%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%AE%9E%E7%8E%B0",
    "https://claudecode.tangshuang.net/tutorial/27.3%20%E8%87%AA%E4%B8%BB%E8%A7%84%E5%88%92%E7%AE%97%E6%B3%95",
    "https://claudecode.tangshuang.net/tutorial/27.4%20%E5%AD%A6%E4%B9%A0%E4%B8%8E%E8%AE%B0%E5%BF%84",
    "https://claudecode.tangshuang.net/tutorial/27.5%20%E8%B7%A8%E8%AF%AD%E8%A8%80%E4%BB%A3%E7%A0%81%E7%94%9F%E6%88%90%E4%B8%8E%E7%90%86%E8%A7%A3",
    "https://claudecode.tangshuang.net/tutorial/28.1%20%E6%A0%B8%E5%BF%83%E7%BB%84%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/28.2%20%E6%A0%B8%E5%BF%83%E7%BB%84%E4%BB%B6%E8%AF%A6%E8%A7%A3",
    "https://claudecode.tangshuang.net/tutorial/29.1%20%E9%A1%B9%E7%9B%AE%E5%88%9D%E5%A7%8B%E5%8C%96",
    "https://claudecode.tangshuang.net/tutorial/29.2%20%E4%BB%BB%E5%8A%A1%E5%A4%84%E7%90%86",
    "https://claudecode.tangshuang.net/tutorial/29.3%20%E4%BB%A3%E7%A0%81%E7%94%9F%E6%88%90%E6%A8%A1%E5%9D%97",
    "https://claudecode.tangshuang.net/tutorial/29.4%20%E4%BB%A3%E7%A0%81%E7%90%86%E8%A7%A3%E6%A8%A1%E5%9D%97",
    "https://claudecode.tangshuang.net/tutorial/29.5%20%E8%B0%83%E8%AF%95%E6%A8%A1%E5%9D%97",
    "https://claudecode.tangshuang.net/tutorial/29.6%20%E9%9B%86%E6%88%90%E4%B8%8E%E6%B5%8B%E8%AF%95",
    "https://claudecode.tangshuang.net/tutorial/30.1%20%E9%83%A8%E7%BD%B2%E6%9E%B6%E6%9E%84%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/30.2%20%E5%85%AC%E6%9C%89%E4%BA%91%E9%83%A8%E7%BD%B2",
    "https://claudecode.tangshuang.net/tutorial/31.1%20%E5%AE%B9%E5%99%A8%E5%8C%96%E9%83%A8%E7%BD%B2",
    "https://claudecode.tangshuang.net/tutorial/31.2%20K8s%E9%83%A8%E7%BD%B2",
    "https://claudecode.tangshuang.net/tutorial/32.1%20%E5%AE%89%E5%85%A8%E9%85%8D%E7%BD%AE%E5%9F%BA%E7%A1%80",
    "https://claudecode.tangshuang.net/tutorial/32.2%20%E4%BC%81%E4%B8%9A%E5%AE%89%E5%85%A8%E9%85%8D%E7%BD%AE",
]

def sanitize_filename(url):
    """Extract and sanitize a filename from URL."""
    path = url.split('/')[-1]
    decoded = unquote(path)
    decoded = decoded.replace('/', '-').replace('\\', '-').replace(':', '-')
    decoded = decoded.replace('*', '').replace('?', '').replace('"', '').replace('<', '').replace('>', '').replace('|', '')
    decoded = decoded.strip()
    if not decoded:
        decoded = "index"
    return decoded + ".md"

def scrape_page(url):
    """Scrape a single page."""
    try:
        response = requests.post(
            f"{API_BASE}/scrape",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "url": url,
                "formats": ["markdown"],
                "onlyMainContent": True,
            },
            timeout=120,
        )
        return response.json()
    except Exception as e:
        return {"success": False, "error": str(e)}

def main():
    # Get existing files
    existing_files = set()
    for f in os.listdir(OUTPUT_DIR):
        if f.endswith('.md'):
            existing_files.add(f)

    # Find missing URLs
    missing_urls = []
    for url in ALL_URLS:
        filename = sanitize_filename(url)
        if filename not in existing_files:
            missing_urls.append(url)

    print(f"Total URLs: {len(ALL_URLS)}")
    print(f"Existing files: {len(existing_files)}")
    print(f"Missing pages: {len(missing_urls)}\n")

    if not missing_urls:
        print("All files already downloaded!")
        return

    # Download missing pages
    success_count = 0
    fail_count = 0

    for i, url in enumerate(missing_urls, 1):
        print(f"[{i}/{len(missing_urls)}] Scraing: {url[:60]}...")

        result = scrape_page(url)

        if result.get("success") and result.get("data", {}).get("markdown"):
            filename = sanitize_filename(url)
            filepath = os.path.join(OUTPUT_DIR, filename)

            content = result["data"]["markdown"]
            title = result["data"].get("metadata", {}).get("title", "")

            # Check if content is just "Loading article..."
            if "Loading article" in content and len(content) < 100:
                print(f"  [SKIP] Page needs JavaScript: {filename}")
                fail_count += 1
                continue

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# {title}\n\n")
                f.write(f"**Original URL**: {url}\n\n")
                f.write("---\n\n")
                f.write(content)

            print(f"  [OK] Saved as: {filename}")
            success_count += 1
        else:
            error = result.get("error", "Unknown error")
            print(f"  [FAIL] {error}")
            fail_count += 1

        # Rate limiting
        if i % 3 == 0 and i < len(missing_urls):
            print(f"  Waiting 20 seconds...")
            time.sleep(20)

    print(f"\n{'='*50}")
    print(f"Download complete!")
    print(f"Success: {success_count} | Failed: {fail_count}")

if __name__ == "__main__":
    main()

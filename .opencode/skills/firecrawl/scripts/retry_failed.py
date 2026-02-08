#!/usr/bin/env python3
"""Retry scraping failed pages with different settings."""

import json
import os
import time
import requests
from urllib.parse import unquote

API_BASE = "https://api.firecrawl.dev/v1"
API_KEY = os.environ.get("fc-d66dcf6fb5f14f6aa6152330f4af8918", "fc-d66dcf6fb5f14f6aa6152330f4af8918")
OUTPUT_DIR = r"H:\BK-share\Joshua_Ob\Joshua_Ob\projects\AI-code\claudecode_tutorials"

# The 13 failed pages
FAILED_URLS = [
    "https://claudecode.tangshuang.net/tutorial/16.1%20%E9%AB%98%E7%BA%A7Skills%E5%BC%80%E5%8F%91",
    "https://claudecode.tangshuang.net/tutorial/17.2%20Skills%20%E9%A1%B9%E7%9B%AE%E7%BB%93%E6%9E%84",
    "https://claudecode.tangshuang.net/tutorial/18.1%20Skills%20%E4%B8%8E%E5%85%B6%E4%BB%96%E5%8A%9F%E8%83%BD%E9%9B%86%E6%88%90",
    "https://claudecode.tangshuang.net/tutorial/19.1%20%E6%8F%92%E4%BB%B6%E6%A6%82%E8%BF%B0",
    "https://claudecode.tangshuang.net/tutorial/22.2%20%E6%8F%92%E4%BB%B6%E9%80%9A%E4%BF%A1",
    "https://claudecode.tangshuang.net/tutorial/22.6%20%E6%8F%92%E4%BB%B6%E5%8F%91%E5%B8%83",
    "https://claudecode.tangshuang.net/tutorial/25.2%20%E4%BB%A3%E7%A0%81%E9%87%8D%E6%9E%84",
    "https://claudecode.tangshuang.net/tutorial/28.1%20%E6%A0%B8%E5%BF%83%E7%BB%84%E4%BB%B6",
    "https://claudecode.tangshuang.net/tutorial/29.5%20%E8%B0%83%E8%AF%95%E6%A8%A1%E5%9D%97",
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

def scrape_page_v1(url, api_key):
    """Try scraping with onlyMainContent=False"""
    try:
        response = requests.post(
            f"{API_BASE}/scrape",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "url": url,
                "formats": ["markdown"],
                "onlyMainContent": False,  # Changed to False
            },
            timeout=120,
        )
        return response.json()
    except Exception as e:
        return {"success": False, "error": str(e)}

def scrape_page_v2(url, api_key):
    """Try scraping with additional formats"""
    try:
        response = requests.post(
            f"{API_BASE}/scrape",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "url": url,
                "formats": ["markdown", "html"],  # Try multiple formats
            },
            timeout=120,
        )
        return response.json()
    except Exception as e:
        return {"success": False, "error": str(e)}

def main():
    print(f"Retrying {len(FAILED_URLS)} failed pages...\n")

    success_count = 0
    fail_count = 0

    for i, url in enumerate(FAILED_URLS, 1):
        filename = sanitize_filename(url)
        print(f"[{i}/{len(FAILED_URLS)}] Retrying: {filename}")

        # Check if already exists
        filepath = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(filepath):
            print(f"  [SKIP] Already exists")
            success_count += 1
            continue

        # Try method 1: onlyMainContent=False
        print(f"  Trying method 1: onlyMainContent=False...")
        result = scrape_page_v1(url, API_KEY)

        # If method 1 failed, try method 2
        if not result.get("success") or not result.get("data", {}).get("markdown"):
            print(f"  Method 1 failed, trying method 2: multiple formats...")
            result = scrape_page_v2(url, API_KEY)

        if result.get("success") and result.get("data", {}).get("markdown"):
            content = result["data"]["markdown"]
            title = result["data"].get("metadata", {}).get("title", "")

            # Check if content is valid
            if "Loading article" not in content or len(content) > 500:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(f"# {title}\n\n")
                    f.write(f"**Original URL**: {url}\n\n")
                    f.write("---\n\n")
                    f.write(content)

                print(f"  [OK] Saved: {filename}")
                success_count += 1
            else:
                print(f"  [SKIP] Content is loading placeholder")
                fail_count += 1
        else:
            error = result.get("error", "Unknown error")
            print(f"  [FAIL] {error}")
            fail_count += 1

        # Rate limiting
        if i < len(FAILED_URLS):
            print(f"  Waiting 20 seconds...")
            time.sleep(20)

    print(f"\n{'='*50}")
    print(f"Retry complete!")
    print(f"Success: {success_count} | Failed: {fail_count}")

if __name__ == "__main__":
    main()

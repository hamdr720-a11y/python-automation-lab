#!/usr/bin/env python3
"""Generic web scraper - fetch and extract content from websites."""

import requests
from bs4 import BeautifulSoup
import sys

def scrape(url):
    try:
        r = requests.get(url, timeout=10, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        
        print(f"Title: {soup.title.text.strip() if soup.title else 'N/A'}")
        print(f"Links: {len(soup.find_all('a'))}")
        print(f"Images: {len(soup.find_all('img'))}")
        print(f"Paragraphs: {len(soup.find_all('p'))}")
        
        # Extract all links
        print("\n=== Links ===")
        for a in soup.find_all('a', href=True)[:20]:
            print(f"  {a['href']}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 web-scraper.py <url>")
        sys.exit(1)
    scrape(sys.argv[1])

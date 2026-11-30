import json
import re
import os
from html.parser import HTMLParser

class HTMLCleaner(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.in_script = False
        
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript'):
            self.in_script = True
        elif tag in ('p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'br'):
            self.text.append("\n")
            
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript'):
            self.in_script = False
            
    def handle_data(self, data):
        if not self.in_script:
            cleaned = data.strip()
            if cleaned:
                self.text.append(cleaned + " ")

def clean_html(html_str):
    if not html_str:
        return ""
    parser = HTMLCleaner()
    parser.feed(html_str)
    raw = "".join(parser.text)
    # clean multiple newlines
    lines = [l.strip() for l in raw.split("\n")]
    lines = [l for l in lines if l]
    return "\n\n".join(lines)

with open('wp_data/pages.json', 'r', encoding='utf-8') as f:
    pages = json.load(f)

with open('wp_data/posts.json', 'r', encoding='utf-8') as f:
    posts = json.load(f)

print(f"Loaded {len(pages)} pages and {len(posts)} posts.")

all_content = []

for p in pages:
    title = p.get('title', {}).get('rendered', '')
    slug = p.get('slug', '')
    link = p.get('link', '')
    content_raw = p.get('content', {}).get('rendered', '')
    content_clean = clean_html(content_raw)
    all_content.append({
        'type': 'page',
        'id': p.get('id'),
        'slug': slug,
        'title': title,
        'link': link,
        'date': p.get('date'),
        'modified': p.get('modified'),
        'content_text': content_clean,
        'content_raw_html': content_raw
    })

for p in posts:
    title = p.get('title', {}).get('rendered', '')
    slug = p.get('slug', '')
    link = p.get('link', '')
    content_raw = p.get('content', {}).get('rendered', '')
    content_clean = clean_html(content_raw)
    all_content.append({
        'type': 'post',
        'id': p.get('id'),
        'slug': slug,
        'title': title,
        'link': link,
        'date': p.get('date'),
        'modified': p.get('modified'),
        'content_text': content_clean,
        'content_raw_html': content_raw
    })

# Also load homepage markdown
if os.path.exists('pages_markdown/home.md'):
    with open('pages_markdown/home.md', 'r', encoding='utf-8') as f:
        home_text = f.read()
    with open('raw_pages/home.html', 'r', encoding='utf-8') as f:
        home_html = f.read()
    all_content.append({
        'type': 'page',
        'id': 0,
        'slug': 'home',
        'title': 'Home',
        'link': 'https://haditechgroup.com/',
        'date': '',
        'modified': '',
        'content_text': home_text,
        'content_raw_html': home_html
    })

with open('all_site_content.json', 'w', encoding='utf-8') as f:
    json.dump(all_content, f, indent=2, ensure_ascii=False)

print("Saved all_site_content.json successfully!")
for item in all_content:
    print(f"[{item['type'].upper()}] {item['title']} ({item['slug']}) - length: {len(item['content_text'])} chars")

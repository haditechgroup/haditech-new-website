import urllib.request
import urllib.parse
import re
import os
import json
import time
from html.parser import HTMLParser

BASE_URL = "https://haditechgroup.com"
DOMAIN = "haditechgroup.com"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.in_script = False
        self.in_style = False
        self.links = []
        self.meta = {}
        self.headings = []
        self.current_tag = None

    def handle_starttag(self, tag, attrs):
        self.current_tag = tag
        attrs_dict = dict(attrs)
        if tag in ('script', 'style', 'noscript'):
            self.in_script = True
        elif tag == 'a' and 'href' in attrs_dict:
            self.links.append((attrs_dict['href'], attrs_dict.get('title', '')))
        elif tag == 'meta':
            name = attrs_dict.get('name') or attrs_dict.get('property')
            content = attrs_dict.get('content')
            if name and content:
                self.meta[name] = content
        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.headings.append((tag, ""))

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript'):
            self.in_script = False
        self.current_tag = None

    def handle_data(self, data):
        if not self.in_script:
            cleaned = data.strip()
            if cleaned:
                self.text_parts.append(cleaned)
                if self.headings and self.current_tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
                    tag, prev = self.headings[-1]
                    if tag == self.current_tag:
                        self.headings[-1] = (tag, (prev + " " + cleaned).strip())

def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            content_type = resp.headers.get('Content-Type', '')
            final_url = resp.geturl()
            raw = resp.read()
            return resp.status, content_type, final_url, raw
    except Exception as e:
        return None, str(e), url, None

def normalize_url(url, current_url):
    if not url:
        return None
    url = url.split('#')[0].strip()
    if not url or url.startswith('mailto:') or url.startswith('tel:') or url.startswith('javascript:'):
        return None
    joined = urllib.parse.urljoin(current_url, url)
    parsed = urllib.parse.urlparse(joined)
    if parsed.netloc == DOMAIN or parsed.netloc == f"www.{DOMAIN}":
        path = parsed.path
        if not path:
            path = "/"
        # remove trailing slash for comparison consistency except root
        if path != "/" and path.endswith('/'):
            path = path[:-1]
        return urllib.parse.urlunparse((parsed.scheme, parsed.netloc, path, '', parsed.query, ''))
    return None

def main():
    visited = set()
    to_visit = [BASE_URL]
    
    # check sitemaps
    for sm in [f"{BASE_URL}/sitemap.xml", f"{BASE_URL}/sitemap_index.xml", f"{BASE_URL}/robots.txt"]:
        st, ct, fu, raw = fetch(sm)
        print(f"Checking {sm} -> {st}")
        if st == 200 and raw:
            text = raw.decode('utf-8', errors='ignore')
            urls = re.findall(r'<loc>(.*?)</loc>', text)
            for u in urls:
                norm = normalize_url(u, BASE_URL)
                if norm and norm not in to_visit:
                    to_visit.append(norm)

    print(f"Initial URLs to crawl: {len(to_visit)}")
    
    scraped_pages = []
    
    while to_visit:
        url = to_visit.pop(0)
        norm = normalize_url(url, BASE_URL)
        if not norm or norm in visited:
            continue
        visited.add(norm)
        print(f"Scraping: {norm}")
        st, ct, final_url, raw = fetch(norm)
        if st != 200 or not raw:
            print(f"Failed to fetch {norm}: {ct}")
            continue
        
        # Only parse HTML
        if 'text/html' in ct or ct == '':
            html_text = raw.decode('utf-8', errors='ignore')
            parser = TextExtractor()
            try:
                parser.feed(html_text)
            except Exception as e:
                print(f"Parse error for {norm}: {e}")
            
            # Find more links
            found_links = re.findall(r'href=[\'"]([^\'"#\s]+)[\'"]', html_text)
            for link in found_links:
                n = normalize_url(link, norm)
                if n and n not in visited and n not in to_visit:
                    # check extension
                    ext = os.path.splitext(urllib.parse.urlparse(n).path)[1].lower()
                    if ext not in ('.jpg', '.jpeg', '.png', '.gif', '.svg', '.css', '.js', '.pdf', '.webp', '.ico', '.woff', '.woff2'):
                        to_visit.append(n)
            
            title_match = re.search(r'<title>(.*?)</title>', html_text, re.IGNORECASE | re.DOTALL)
            title = title_match.group(1).strip() if title_match else ""
            
            # extract emails and phones
            emails = list(set(re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', html_text)))
            # extract clean text
            text_content = "\n".join(parser.text_parts)
            
            page_data = {
                'url': norm,
                'final_url': final_url,
                'title': title,
                'meta': parser.meta,
                'headings': parser.headings,
                'emails': emails,
                'raw_html': html_text,
                'text_content': text_content
            }
            scraped_pages.append(page_data)
        time.sleep(0.5)

    print(f"\nTotal pages scraped: {len(scraped_pages)}")
    
    os.makedirs("raw_pages", exist_ok=True)
    os.makedirs("pages_markdown", exist_ok=True)
    
    summary_data = []
    
    for idx, p in enumerate(scraped_pages):
        slug = urllib.parse.urlparse(p['url']).path.strip('/').replace('/', '_')
        if not slug:
            slug = "home"
        
        # Save raw HTML
        html_file = os.path.join("raw_pages", f"{slug}.html")
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(p['raw_html'])
            
        # Save Markdown / readable text
        md_file = os.path.join("pages_markdown", f"{slug}.md")
        with open(md_file, 'w', encoding='utf-8') as f:
            f.write(f"# {p['title'] or slug}\n\n")
            f.write(f"**URL:** {p['url']}\n\n")
            if p['meta'].get('description'):
                f.write(f"**Description:** {p['meta']['description']}\n\n")
            if p['emails']:
                f.write(f"**Emails Found:** {', '.join(p['emails'])}\n\n")
            f.write("## Headings\n")
            for tag, h in p['headings']:
                if h:
                    f.write(f"- **{tag.upper()}**: {h}\n")
            f.write("\n## Page Content\n\n")
            f.write(p['text_content'])
            f.write("\n")
            
        summary_data.append({
            'url': p['url'],
            'title': p['title'],
            'description': p['meta'].get('description', ''),
            'emails': p['emails'],
            'headings': [h for _, h in p['headings'] if h],
            'html_file': html_file,
            'md_file': md_file,
            'content_length': len(p['text_content'])
        })
        
    with open("haditech_complete_data.json", 'w', encoding='utf-8') as f:
        json.dump(scraped_pages, f, indent=2, ensure_ascii=False)
        
    with open("haditech_summary.json", 'w', encoding='utf-8') as f:
        json.dump(summary_data, f, indent=2, ensure_ascii=False)
        
    print("Done! Files saved successfully.")

if __name__ == '__main__':
    main()

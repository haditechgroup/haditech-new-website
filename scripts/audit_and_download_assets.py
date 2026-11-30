import urllib.request
import urllib.parse
import json
import os
import re

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.read()
    except Exception as e:
        return None, str(e).encode()

def main():
    print("=== AUDITING WEBSITE ASSETS & ENDPOINTS ===")
    
    # 1. Download all media & images found across HTML files
    os.makedirs("downloaded_assets", exist_ok=True)
    
    img_urls = set()
    for root, dirs, files in os.walk("raw_pages"):
        for f in files:
            if f.endswith(".html"):
                with open(os.path.join(root, f), 'r', encoding='utf-8') as fh:
                    content = fh.read()
                # find all image and asset links
                srcs = re.findall(r'(?:src|href)=[\'"]([^\'"#\s]+)[\'"]', content)
                for s in srcs:
                    if 'haditechgroup.com' in s:
                        ext = os.path.splitext(urllib.parse.urlparse(s).path)[1].lower()
                        if ext in ['.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.ico', '.pdf', '.css', '.js']:
                            img_urls.add(s)

    # Also add media from media.json
    if os.path.exists("wp_data/media.json"):
        with open("wp_data/media.json", 'r', encoding='utf-8') as mf:
            media_list = json.load(mf)
            for m in media_list:
                if 'source_url' in m:
                    img_urls.add(m['source_url'])

    print(f"Total asset URLs discovered: {len(img_urls)}")
    for asset_url in sorted(img_urls):
        fname = os.path.basename(urllib.parse.urlparse(asset_url).path)
        if not fname:
            continue
        dest_path = os.path.join("downloaded_assets", fname)
        if not os.path.exists(dest_path):
            print(f"Downloading asset: {asset_url} -> {dest_path}")
            st, data = fetch(asset_url)
            if st == 200 and data:
                with open(dest_path, 'wb') as df:
                    df.write(data)
                print(f" Saved ({len(data)} bytes)")
            else:
                print(f" Failed: {st}")
        else:
            print(f" Already downloaded: {fname}")

    # 2. Check comments, users, navigation, and block templates
    extra_endpoints = {
        'types': 'https://haditechgroup.com/wp-json/wp/v2/types',
        'taxonomies': 'https://haditechgroup.com/wp-json/wp/v2/taxonomies',
        'comments': 'https://haditechgroup.com/wp-json/wp/v2/comments',
        'block_types': 'https://haditechgroup.com/wp-json/wp/v2/block-types',
        'settings': 'https://haditechgroup.com/wp-json/wp/v2/settings'
    }
    
    for name, ep in extra_endpoints.items():
        st, data = fetch(ep)
        print(f"Endpoint {name}: Status {st}")
        if st == 200 and data:
            try:
                j = json.loads(data.decode('utf-8'))
                with open(os.path.join("wp_data", f"{name}.json"), 'w', encoding='utf-8') as out:
                    json.dump(j, out, indent=2)
            except Exception as e:
                print(f"Parse error for {name}: {e}")

    print("\nAudit and full asset backup complete!")

if __name__ == '__main__':
    main()

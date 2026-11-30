import urllib.request
import json
import os

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode('utf-8', errors='ignore'))
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def main():
    endpoints = {
        'site_info': 'https://haditechgroup.com/wp-json/',
        'pages': 'https://haditechgroup.com/wp-json/wp/v2/pages?per_page=100',
        'posts': 'https://haditechgroup.com/wp-json/wp/v2/posts?per_page=100',
        'media': 'https://haditechgroup.com/wp-json/wp/v2/media?per_page=100',
        'categories': 'https://haditechgroup.com/wp-json/wp/v2/categories?per_page=100',
        'tags': 'https://haditechgroup.com/wp-json/wp/v2/tags?per_page=100',
        'users': 'https://haditechgroup.com/wp-json/wp/v2/users?per_page=100',
    }
    
    os.makedirs("wp_data", exist_ok=True)
    
    results = {}
    for name, url in endpoints.items():
        print(f"Fetching {name} from {url}...")
        data = fetch_json(url)
        results[name] = data
        with open(os.path.join("wp_data", f"{name}.json"), 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
    # Print summary
    if results['site_info']:
        print("Site Name:", results['site_info'].get('name'))
        print("Site Description:", results['site_info'].get('description'))
        print("Namespaces:", results['site_info'].get('namespaces'))
        
    for k in ['pages', 'posts', 'media', 'categories', 'tags', 'users']:
        if isinstance(results.get(k), list):
            print(f"Total {k}: {len(results[k])}")
            for item in results[k]:
                title = item.get('title', {}).get('rendered', '') if isinstance(item.get('title'), dict) else item.get('name', '')
                slug = item.get('slug', '')
                link = item.get('link', '')
                print(f"  - [{slug}] {title} ({link})")

if __name__ == '__main__':
    main()

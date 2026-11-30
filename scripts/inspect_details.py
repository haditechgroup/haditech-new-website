import json

with open('all_site_content.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data:
    print('='*60)
    print(f"TITLE: {item['title']} | SLUG: {item['slug']} | URL: {item['link']}")
    print('='*60)
    print(item['content_text'])
    print("\n\n")

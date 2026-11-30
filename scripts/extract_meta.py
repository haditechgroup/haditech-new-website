import re
import json

with open('raw_pages/36-2.html', 'r', encoding='utf-8') as f:
    html = f.read()

wa = set(re.findall(r'https?://(?:api\.)?whatsapp\.com/[^\s\'"<>]+|https?://wa\.me/[^\s\'"<>]+', html))
print('WhatsApp links found in 36-2:')
for w in wa:
    print(' -', w)

links = set(re.findall(r'href=[\'"]([^\'"#\s]+)[\'"]', html))
for l in sorted(links):
    if any(k in l.lower() for k in ['whatsapp', 'tel:', 'mailto:', 'contact']):
        print(' Link:', l)

# Also check theme & plugins across HTML files
with open('raw_pages/true_home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

themes = set(re.findall(r'/wp-content/themes/([^/\'"]+)', home_html))
plugins = set(re.findall(r'/wp-content/plugins/([^/\'"]+)', home_html))
print('Theme:', themes)
print('Plugins:', plugins)

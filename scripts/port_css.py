import os
import shutil

src_ch = r'C:\Users\Acer\Videos\church-website\church-website-redesign'
dest = r'c:\Users\Acer\Music\Singapore-Audit-Website-Redesign'

for css_f in ['style.css', 'footer.css', 'responsive-fixes.css']:
    shutil.copy2(os.path.join(src_ch, 'css', css_f), os.path.join(dest, 'css', css_f))

footer_path = os.path.join(dest, 'css', 'footer.css')
with open(footer_path, 'r', encoding='utf-8') as f:
    fc = f.read()

fc = fc.replace('SHARED SITE FOOTER COMPONENT (SOLID DEEP NAVY BLUE)', 'SHARED SITE FOOTER COMPONENT — HADITECH PTE LTD (SOLID DEEP NAVY BLUE)')
fc = fc.replace('img[alt*="Cornerstone"]', 'img.footer-logo-img')
fc = fc.replace('var(--color-primary, #C59B27)', 'var(--color-primary, #2455D6)')

with open(footer_path, 'w', encoding='utf-8') as f:
    f.write(fc)

print("CSS files copied and updated cleanly.")

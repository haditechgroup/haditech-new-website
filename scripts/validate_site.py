import os
import re

target_dir = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign"
pages = ["index.html", "about.html", "services.html", "courses.html", "industries.html", "contact.html"]

print("=== 1. VERIFYING GENERATED HTML PAGES ===")
all_ok = True
for page in pages:
    path = os.path.join(target_dir, page)
    if not os.path.exists(path):
        print("MISSING:", page)
        all_ok = False
        continue
    size = os.path.getsize(path)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Check for placeholder or church mentions
    church_terms = ["church", "pastor", "clint", "rugby", "worship", "christ", "bible"]
    found_church = [t for t in church_terms if re.search(r"\b" + t + r"\b", content, re.IGNORECASE)]

    # Check broken asset links
    img_matches = re.findall(r'src=["\'](assets/[^"\']+)["\']', content)
    missing_imgs = [img for img in img_matches if not os.path.exists(os.path.join(target_dir, img))]

    # Check css/js links
    css_matches = re.findall(r'href=["\'](css/[^"\']+)["\']', content)
    missing_css = [css for css in css_matches if not os.path.exists(os.path.join(target_dir, css))]

    print(f"{page:16} : {size:6} bytes | Church terms: {found_church} | Missing imgs: {missing_imgs} | Missing css: {missing_css}")
    if found_church or missing_imgs or missing_css:
        all_ok = False

print("\n=== 2. VERIFYING JAVASCRIPT & ASSETS ===")
js_path = os.path.join(target_dir, "js", "main.js")
print(f"js/main.js exists: {os.path.exists(js_path)} ({os.path.getsize(js_path)} bytes)")

img_dir = os.path.join(target_dir, "assets", "images")
print(f"Images count: {len(os.listdir(img_dir))}")

print("\n=== 3. VERIFYING PRESERVED DATA & SCRIPTS ===")
data_dir = os.path.join(target_dir, "data")
scripts_dir = os.path.join(target_dir, "scripts")
print(f"data/ contents: {len(os.listdir(data_dir))} files/folders")
print(f"scripts/ contents: {len(os.listdir(scripts_dir))} scripts")

print("\nOVERALL VALIDATION STATUS:", "SUCCESS - 100% CLEAN!" if all_ok else "FAILED")

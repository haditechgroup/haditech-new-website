import os

target = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign"
pages = ["index.html","about.html","services.html","courses.html","industries.html","contact.html"]

old = 'href="css/responsive-fixes.css">'
insert = '\n  <link rel="stylesheet" href="css/haditech-patch.css">'

for page in pages:
    path = os.path.join(target, page)
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if "haditech-patch.css" not in text:
        text = text.replace(old, old + insert)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("Patched:", page)
    else:
        print("Already patched:", page)
print("Done patching all pages.")

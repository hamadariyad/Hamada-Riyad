import re, glob
files = glob.glob("*.html")
target = "index.html" if "index.html" in files else files[0]
t = open(target, encoding="utf-8").read()

pill = '''
<style>
.support-pill{ display:flex; align-items:center; justify-content:center; gap:10px; background:#16a34a; color:#fff; border-radius:999px; padding:14px 22px; font-weight:800; font-size:18px; text-decoration:none; box-shadow:0 8px 20px rgba(22,163,74,.35); margin:16px auto; width:fit-content; min-width:260px; }
.support-pill svg{ width:26px; height:26px; flex-shrink:0; }
.support-pill:active{ transform:scale(.97); }
</style>
<a class="support-pill" href="https://wa.me/201141155147?text=محتاج%20مساعدة" target="_blank">
محتاج المساعدة؟
<svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>
</a>
'''

t = re.sub(r'<!--.*?الدعم الفني.*?-->', '', t, flags=re.S)
if "الدعم الفني" in t:
    t = re.sub(r'<[^>]*>[^<]*الدعم الفني[^<]*</[^>]*>', pill, t, count=1)
    t = t.replace("الدعم الفني", "محتاج المساعدة؟")
else:
    t = t.replace("</body>", pill + "\n</body>")

open(target, "w", encoding="utf-8").write(t)
print(f"اتركب في {target} ✅")

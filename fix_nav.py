import re, glob
nav = """<nav class="bottom-nav"><a href="home.html" data-nav="home"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/></svg><span>الرئيسية</span></a><a href="notifications.html" data-nav="notifications"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></svg><span>الإشعارات</span></a><a href="account.html" data-nav="account"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.5-6 8-6s8 2 8 6"/></svg><span>صفحتي</span></a><a href="#" onclick="logout();return false;" data-nav="logout"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="M16 17l5-5-5-5"/><path d="M21 12H9"/></svg><span>خروج</span></a></nav>"""
for f in glob.glob("*.html"):
    t=open(f,encoding="utf-8").read()
    nt, n = re.subn(r'<nav[^>]*>.*?</nav>', nav, t, flags=re.DOTALL)
    if n: open(f,"w",encoding="utf-8").write(nt); print(f+" اتظبط ✅")
print("خلص 🔥")

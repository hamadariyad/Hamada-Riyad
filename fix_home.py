t=open("home.html",encoding="utf-8").read()
add='''
<style>
.supportNew{ margin:16px auto !important; }
.supportCard{ background:#16a34a !important; border-radius:999px !important; padding:14px 22px !important; display:flex !important; align-items:center !important; justify-content:center !important; gap:10px !important; box-shadow:0 8px 20px rgba(22,163,74,.35) !important; }
.supportCard b, .supportCard span, .supportCard p{ color:#fff !important; }
.supportCard small, .supportCard p{ display:none !important; }
.supportCard svg{ stroke:#fff !important; }
</style>
<script>
try{ var b=document.querySelector('.supportCard b'); if(b) b.textContent='محتاج المساعدة؟'; }catch(e){}
</script>
'''
if "support-pill-fix" not in t:
    t=t.replace("</body>", "<!--support-pill-fix-->"+add+"\n</body>")
    open("home.html","w",encoding="utf-8").write(t)
    print("اتركب في home ✅")
else:
    print("موجود")

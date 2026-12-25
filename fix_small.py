t=open("home.html",encoding="utf-8").read()
add='''
<style>
.supportNew{ display:flex !important; justify-content:flex-start !important; margin:10px 0 !important; }
.supportCard{ min-width:0 !important; width:auto !important; padding:8px 14px !important; font-size:14px !important; gap:6px !important; }
.supportCard b{ font-size:14px !important; }
.supportCard svg{ width:18px !important; height:18px !important; }
</style>
'''
if "support-small-left" not in t:
    t=t.replace("</body>", "<!--support-small-left-->"+add+"\n</body>")
    open("home.html","w",encoding="utf-8").write(t)
    print("اتصغرت ✅")
else:
    print("موجود")

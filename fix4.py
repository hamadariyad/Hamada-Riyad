t=open('admin.html',encoding='utf-8').read()
t=t.replace(
  'flex:1;min-width:0;background:#0f1a2e',
  'flex:1 1 320px;min-width:300px;max-width:100%;background:#0f1a2e'
)
t=t.replace(
  'display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap',
  'display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap'
)
open('admin.html','w',encoding='utf-8').write(t)
print("تم")

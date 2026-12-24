import re
t=open('index.html',encoding='utf-8').read()

# SVG ايقونات نضيفة
home='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>'
bell='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>'
user='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>'
logout='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="M16 17l5-5-5-5"/><path d="M21 12H9"/></svg>'

# استبدل اي ايموجي في شريط التنقل السفلي
# لو عندك ايموجي 🏠 🔔 👤 🚪 او غيرها هيتبدلوا
t=t.replace('🏠', home).replace('🏡', home)
t=t.replace('🔔', bell).replace('🔔', bell)
t=t.replace('👤', user).replace('👨', user).replace('🧑', user)
t=t.replace('🚪', logout).replace('🚶', logout)

# ايقونة البروفايل اللي فوق جنب الرقم - لو كانت span او div فيها ايموجي
# هنخلي اي 👤 في الصفحة كلها SVG
# ولو الايقونة صورة صغيرة هنكبرها
open('index.html','w',encoding='utf-8').write(t)
print("تم - اتحولوا SVG")

t=open('admin.html',encoding='utf-8').read()

# 1. رجع renderCharge الاصلي النضيف + فلتر
import re
start=t.find("function renderCharge(){")
end=t.find("function renderActive(){")
new='''let chargeFilter='pending';
function setChargeFilter(f){ chargeFilter=f; renderCharge(); }
function renderCharge(){
  let all=depositsList||[];
  let pending=all.filter(d=>d.status==='pending');
  let done=all.filter(d=>d.status!=='pending');
  let list=chargeFilter==='done'?done:pending;
  document.getElementById('countCharge').innerText=all.length;
  document.getElementById('cCharge').innerText='('+all.length+')';
  let tabs='<div style="display:flex;gap:10px;margin-bottom:12px">'
    +'<div onclick="setChargeFilter(\\'pending\\')" style="flex:1;text-align:center;padding:14px 6px;border-radius:14px;cursor:pointer;background:'+(chargeFilter==='pending'?'#d4a017;color:#000':'#0f1a2e')+';border:1px solid #22304a"><b>طلبات جديدة</b><br><b style="font-size:22px">'+pending.length+'</b></div>'
    +'<div onclick="setChargeFilter(\\'done\\')" style="flex:1;text-align:center;padding:14px 6px;border-radius:14px;cursor:pointer;background:'+(chargeFilter==='done'?'#d4a017;color:#000':'#0f1a2e')+';border:1px solid #22304a"><b>تم الرد عليها</b><br><b style="font-size:22px">'+done.length+'</b></div></div>';
  if(!list.length){ document.getElementById('listCharge').innerHTML=tabs+'<p style="text-align:center;color:#8899b0;padding:20px">'+(chargeFilter==='done'?'لسه مفيش طلبات تم الرد عليها':'لسه مفيش طلبات شحن')+'</p>'; return; }
  document.getElementById('listCharge').innerHTML=tabs+list.map(d=>{
    let badge=d.status==='approved'?'<span class="badge done">تم التأكيد</span>':d.status==='rejected'?'<span class="badge no">مرفوض</span>':'<span class="badge wait">معلق - مستنيك</span>';
    let shot=esc(d.shot_url||'');
    let shotHtml=shot?'<img class="shotImg" src="'+shot+'">':'';
    let btns=d.status==='pending'?'<div class="row"><button class="btnGreen" onclick="approveDeposit(\\''+esc(d.id)+'\\')">تأكيد</button><button class="btnRed" onclick="rejectDeposit(\\''+esc(d.id)+'\\')">رفض</button></div><button class="waBtn" onclick="chatDeposit(\\''+esc(d.id)+'\\')">كلم العميل واتساب</button>':'';
    let methodName=d.method==='vodafone_cash'?'فودافون كاش':d.method==='etisalat_cash'?'اتصالات كاش':d.method==='instapay'?'انستا باي':esc(d.method);
    return '<div class="req"><b>شحن رصيد - '+esc(d.amount)+' جنيه</b> '+badge+'<p>رقم العميل: '+esc(d.user_phone)+'<br>طريقة الدفع: '+methodName+'<br>رقم اللي حوّل منه: '+esc(d.from_phone||'')+'<br>'+esc(new Date(d.created_at).toLocaleString('ar-EG'))+'</p>'+shotHtml+btns+'<button class="delBtn" onclick="deleteItem(\\'deposits\\',\\''+esc(d.id)+'\\')">حذف الطلب</button></div>';
  }).join('');
}
'''
t=t[:start]+new+t[end:]
open('admin.html','w',encoding='utf-8').write(t)
print("تم")

import re
t=open('admin.html',encoding='utf-8').read()

# استبدل renderCharge بنسخة مقسومة مربعين جنب بعض
old_start=t.find("function renderCharge(){")
old_end=t.find("function renderActive(){")
new_render='''function renderCharge(){
  let all=depositsList||[];
  let pending=all.filter(d=>d.status==='pending');
  let done=all.filter(d=>d.status!=='pending');
  document.getElementById('countCharge').innerText=all.length;
  document.getElementById('cCharge').innerText='('+all.length+')';
  function card(d){
    let badge=d.status==='approved'?'<span class="badge done">تم التأكيد</span>':d.status==='rejected'?'<span class="badge no">مرفوض</span>':'<span class="badge wait">معلق - مستنيك</span>';
    let shot=esc(d.shot_url||'');
    let shotHtml=shot?'<img class="shotImg" src="'+shot+'">':'';
    let btns=d.status==='pending'?'<div class="row"><button class="btnGreen" onclick="approveDeposit(\\''+esc(d.id)+'\\')">تأكيد</button><button class="btnRed" onclick="rejectDeposit(\\''+esc(d.id)+'\\')">رفض</button></div><button class="waBtn" onclick="chatDeposit(\\''+esc(d.id)+'\\')">كلم العميل واتساب</button>':'';
    let methodName=d.method==='vodafone_cash'?'فودافون كاش':d.method==='etisalat_cash'?'اتصالات كاش':d.method==='instapay'?'انستا باي':esc(d.method);
    return '<div class="req"><b>شحن رصيد - '+esc(d.amount)+' جنيه</b> '+badge+'<p>رقم العميل: '+esc(d.user_phone)+'<br>طريقة الدفع: '+methodName+'<br>رقم اللي حوّل منه: '+esc(d.from_phone||'')+'<br>'+esc(new Date(d.created_at).toLocaleString('ar-EG'))+'</p>'+shotHtml+btns+'<button class="delBtn" onclick="deleteItem(\\'deposits\\',\\''+esc(d.id)+'\\')">حذف الطلب</button></div>';
  }
  let col=(title,list,empty)=>'<div style="flex:1;min-width:0;background:#0f1a2e;border:1px solid #22304a;border-radius:14px;padding:10px"><h3 style="text-align:center;margin:6px 0">'+title+' ('+list.length+')</h3>'+(list.length?list.map(card).join(''):'<p style="text-align:center;color:#8899b0;padding:20px">'+empty+'</p>')+'</div>';
  document.getElementById('listCharge').innerHTML='<div style="display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap">'+col('طلبات جديدة',pending,'مفيش طلبات جديدة')+col('تم الرد عليها',done,'لسه مفيش طلبات تم الرد عليها')+'</div>';
}
'''
t=t[:old_start]+new_render+t[old_end:]
open('admin.html','w',encoding='utf-8').write(t)
print("تم")

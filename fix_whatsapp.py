import re
t=open("subscribe.html",encoding="utf-8").read()
code="""
  // رسالة أوتوماتيك للأدمن والعميل
  try{
    const _adminPhone="201299991920";
    const _pkg = (typeof pkgName!=="undefined"?pkgName:(typeof pkg!=="undefined"?pkg:""));
    const _name = (typeof custName!=="undefined"?custName:(typeof fullName!=="undefined"?fullName:""));
    const _act = (typeof actNum!=="undefined"?actNum:(typeof phone!=="undefined"?phone:""));
    const _price = (typeof price!=="undefined"?price:"");
    await fetch(SB_URL+"/functions/v1/send-whatsapp",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+SB_KEY,apikey:SB_KEY},body:JSON.stringify({to:_adminPhone,mode:"order_admin",pkg:_pkg,name:_name,actNum:_act,price:_price})});
    await fetch(SB_URL+"/functions/v1/send-whatsapp",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+SB_KEY,apikey:SB_KEY},body:JSON.stringify({to:_act,mode:"order_customer",pkg:_pkg,name:_name,actNum:_act,price:_price})});
  }catch(e){}
"""
if "order_admin" not in t:
    t=re.sub(r"(create_order_secure[^\n]*\n)", r"\1"+code, t, count=1)
    open("subscribe.html","w",encoding="utf-8").write(t)
    print("اتركب ✅")
else:
    print("متركب قبل كده")

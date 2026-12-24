t = open('admin.html', encoding='utf-8').read()
start = t.find("async function sendWhatsApp")
new_fn = '''const ULTRA_INSTANCE = "198626";
const ULTRA_TOKEN = "soebj1hyj17sc948";
async function sendWhatsApp(to, body){
  try{
    let phone = String(to).replace(/[^0-9]/g,'');
    if(phone.startsWith('0')) phone = '20' + phone.slice(1);
    await fetch("https://api.ultramsg.com/instance"+ULTRA_INSTANCE+"/messages/chat", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({token: ULTRA_TOKEN, to: phone, body: body})});
  }catch(e){ console.log("whatsapp err", e); }
}'''
end = t.find("\n}", start)
t2 = t[:start] + new_fn + t[end+2:]
open('admin.html','w',encoding='utf-8').write(t2)
print("تم بنجاح")

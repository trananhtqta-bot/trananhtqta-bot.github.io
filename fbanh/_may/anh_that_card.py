# Khung anh that (Wikimedia) + chu: dung cho Tam Toa, Chua Mau, (va Be Go khi co anh)
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps
LORA="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
def F(s,w):
    f=ImageFont.truetype(LORA,s); f.set_variation_by_name(w); return f
THEME={
 "tamtoa":{"bg":(110,18,22),"gold":(230,192,110),"ink":(248,232,200),"ten":"TAM TOÀ THÁNH MẪU","phu":"Cộng Đồng Tứ Phủ"},
 "chuamau":{"bg":(14,70,72),"gold":(232,196,112),"ink":(240,236,220),"ten":"CHÚA MẪU PHƯƠNG NAM","phu":"Bà Chúa Xứ · Linh Sơn Thánh Mẫu · Thiên Hậu"},
 "bego":{"bg":(33,77,67),"gold":(214,190,150),"ink":(243,237,225),"ten":"BÈ GỖ TRÊN SÔNG","phu":"SOI TÂM · SỬA MÌNH"}}
def wrap(d,t,f,mw):
    L=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: L.append(c); c=w
    L.append(c); return L
def card(out,page,anh,kicker,title,body,credit=""):
    th=THEME[page]; W,H=1080,1350; PH=760
    im=Image.new("RGB",(W,H),th["bg"]); d=ImageDraw.Draw(im)
    ph=ImageOps.fit(Image.open(anh).convert("RGB"),(W,PH),Image.LANCZOS,centering=(0.5,0.45))
    im.paste(ph,(0,0))
    if credit:
        f=F(18,"Regular"); tw=d.textlength(credit,font=f)
        d.rectangle([W-tw-28,PH-38,W,PH],fill=(0,0,0)); d.text((W-tw-14,PH-32),credit,font=f,fill=(225,225,225))
    d.rectangle([0,PH,W,PH+6],fill=th["gold"])
    y=PH+40
    d.text((70,y),kicker.upper(),font=F(26,"SemiBold"),fill=th["gold"]); y+=50
    for ln in wrap(d,title,F(52,"Bold"),940): d.text((70,y),ln,font=F(52,"Bold"),fill=th["ink"]); y+=66
    y+=14
    for ln in wrap(d,body,F(30,"Regular"),940)[:4]: d.text((70,y),ln,font=F(30,"Regular"),fill=th["ink"]); y+=44
    d.line([70,H-92,W-70,H-92],fill=th["gold"],width=1)
    d.text((70,H-72),th["ten"],font=F(26,"SemiBold"),fill=th["gold"])
    fp=F(20,"Regular"); d.text((W-70-d.textlength(th["phu"],font=fp),H-68),th["phu"],font=fp,fill=th["gold"])
    im.save(out,quality=90)

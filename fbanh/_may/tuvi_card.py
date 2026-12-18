from PIL import Image, ImageDraw, ImageFont
LORA="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
def F(s,w):
    f=ImageFont.truetype(LORA,s); f.set_variation_by_name(w); return f
def wrap(d,t,f,mw):
    L=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: L.append(c); c=w
    L.append(c); return L
def block(d,t,f,y,mw,fill,lh=1.45,W=1080):
    for ln in wrap(d,t,f,mw):
        d.text(((W-d.textlength(ln,font=f))/2,y),ln,font=f,fill=fill); y+=int(f.size*lh)
    return y
def card(out,kicker,title,body,**k):
    W,H=1080,1350; gold=(222,184,110)
    im=Image.new("RGB",(W,H),(92,18,20))
    n=Image.effect_noise((W,H),18).convert("L").point(lambda v:60 if v>140 else 0)
    im=Image.composite(Image.new("RGB",(W,H),(80,14,16)),im,n); d=ImageDraw.Draw(im)
    d.rectangle([50,50,W-50,H-50],outline=gold,width=3); d.rectangle([66,66,W-66,H-66],outline=gold,width=1)
    block(d,kicker,F(30,"Medium"),170,900,gold)
    y=block(d,title,F(66,"Bold"),300,860,(245,225,180),1.32)
    d.line([480,y+30,600,y+30],fill=gold,width=2)
    block(d,body,F(38,"Regular"),y+80,820,(235,210,170),1.55)
    block(d,"TỬ VI TRẦN GIA",F(34,"SemiBold"),H-215,900,gold)
    block(d,"Tử Vi Đẩu Số · Bát Tự Tử Bình · Kinh Dịch",F(24,"Regular"),H-165,900,(200,170,120))
    block(d,"Xem chi tiết lá số · Zalo 0348978862",F(28,"SemiBold"),H-122,900,gold)
    im.save(out,quality=92)

import sys
from PIL import Image, ImageDraw, ImageFont
LORA="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
BVP="/root/.fonts/BeVietnamPro-%s.ttf"
GREEN=(33,77,67); BEIGE=(243,237,225); BROWN=(138,90,50); INK=(41,44,41)
def lora(s,w="Bold"):
    f=ImageFont.truetype(LORA,s); f.set_variation_by_name(w); return f
def bvp(s,w="Regular"): return ImageFont.truetype(BVP%w,s)
def wrap(d,t,f,mw):
    L=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: L.append(c); c=w
    L.append(c); return L
def draw_block(d,t,f,x,y,mw,fill,lh=1.45,center=False,W=1080):
    for ln in wrap(d,t,f,mw):
        xx=(W-d.textlength(ln,font=f))/2 if center else x
        d.text((xx,y),ln,font=f,fill=fill); y+=int(f.size*lh)
    return y
def card(out, kicker, title, body, action, logo=__import__("os").path.join(__import__("os").path.dirname(__file__),"logo_bego.jpg")):
    W,H=1080,1350
    im=Image.new("RGB",(W,H),BEIGE); d=ImageDraw.Draw(im)
    lg=Image.open(logo).convert("RGB").resize((150,150),Image.LANCZOS)
    m=Image.new("L",(150,150),0); ImageDraw.Draw(m).ellipse([3,3,147,147],fill=255)
    im.paste(lg,(70,60),m)
    d.text((240,100),"BÈ GỖ TRÊN SÔNG",font=lora(30,"SemiBold"),fill=GREEN)
    d.text((240,145),"SOI TÂM · SỬA MÌNH",font=bvp(22,"Medium"),fill=BROWN)
    y=300
    d.text((80,y),kicker.upper(),font=bvp(26,"SemiBold"),fill=BROWN); y+=60
    y=draw_block(d,title,lora(66,"Bold"),80,y,920,GREEN,1.25)
    d.line([80,y+25,200,y+25],fill=BROWN,width=4); y+=70
    y=draw_block(d,body,bvp(36),80,y,920,INK,1.55)
    # action box
    f=bvp(34,"Medium"); lines=wrap(d,action,f,840)
    bh=90+len(lines)*int(34*1.5)
    by=max(y+50,H-110-bh)
    d.rounded_rectangle([80,by,1000,by+bh],radius=22,fill=GREEN)
    d.text((120,by+28),"THỰC HÀNH HÔM NAY",font=bvp(24,"SemiBold"),fill=(214,190,150))
    yy=by+72
    for ln in lines: d.text((120,yy),ln,font=f,fill=BEIGE); yy+=int(34*1.5)
    d.text((80,H-70),"#begotrensong  #soitamsuaminh",font=bvp(24),fill=BROWN)
    im.save(out,quality=92); print("saved",out)
if __name__=="__main__":
    import json; a=json.load(open(sys.argv[1])); card(**a)

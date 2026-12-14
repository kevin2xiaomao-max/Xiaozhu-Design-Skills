#!/usr/bin/env python3
"""Generate website images (phone mockups, style board, icon set) with PIL.
Reference method: ui-terms handbook shows the same screen in many styles;
icon-design shows glyph sets at use size on light/dark. All artwork original.
Run: python3 scripts/make-images.py  -> docs/assets/*.png"""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "assets")
os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
PAPER=(247,247,241); DEEP=(6,26,19); INK=(18,38,30); MUT=(92,107,98)
BRAND=(20,107,82); MINT=(126,211,178); SOFT=(220,239,230); LINE=(226,230,220); WHITE=(255,255,252)

def font(bold, size): return ImageFont.truetype(FB if bold else FR, size)
def rr(d, box, r, **kw): d.rounded_rectangle(box, radius=r, **kw)
def txt(d, xy, s, f, fill, anchor="la"): d.text(xy, s, font=f, fill=fill, anchor=anchor)

def phone(w=620, h=1240, bg=PAPER):
    img = Image.new("RGBA", (w, h), (0,0,0,0))
    d = ImageDraw.Draw(img)
    rr(d, [4,4,w-5,h-5], 84, fill=bg, outline=(200,205,198), width=3)
    rr(d, [w//2-70, 26, w//2+70, 58], 16, fill=DEEP)  # island
    return img, d

def tabbar(d, w, h, dark=False):
    y = h-150
    rr(d, [36,y,w-36,h-36], 56, fill=(16,42,32) if dark else WHITE, outline=LINE, width=2)
    labels = ["今天","待办","","日历","经营"]
    for i,lab in enumerate(labels):
        cx = 96 + i*((w-192)//4)
        if lab == "":
            d.ellipse([cx-42,y+16,cx+42,y+100], fill=BRAND)
            d.line([cx,y+38,cx,y+78], fill=WHITE, width=9)
            d.line([cx-20,y+58,cx+20,y+58], fill=WHITE, width=9)
        else:
            col = BRAND if i==0 else MUT
            d.ellipse([cx-16,y+26,cx+16,y+58], outline=col, width=6)
            txt(d,(cx,y+66),lab,font(i==0,26),col,anchor="ma")

def home():
    img,d = phone()
    txt(d,(118,104),"今天",font(True,52),INK)
    for i in range(3): d.line([52,118+i*20,92,118+i*20],fill=INK,width=8)
    rr(d,[430,96,572,156],30,fill=SOFT); txt(d,(501,126),"AI 助手",font(True,30),BRAND,anchor="mm")
    rr(d,[40,190,580,470],40,fill=DEEP)
    txt(d,(76,226),"今日营业额",font(False,30),(169,189,178))
    txt(d,(76,272),"¥ 3,286",font(True,84),PAPER)
    txt(d,(76,384),"毛利 ¥1,142 · 订单 46",font(False,30),MINT)
    for i,(t,s) in enumerate([("待办","配送 3 · 收款 2"),("日历","周二 · 供应商对账"),("备忘","新品上架清单")]):
        y=506+i*150
        rr(d,[40,y,580,y+126],32,fill=WHITE,outline=LINE,width=2)
        d.ellipse([72,y+38,122,y+88],fill=SOFT)
        txt(d,(148,y+26),t,font(True,36),INK); txt(d,(148,y+74),s,font(False,28),MUT)
    tabbar(d,620,1240)
    img.save(f"{OUT}/soda-home.png")

def sidebar():
    img,d = phone(bg=DEEP)
    # sidebar list
    txt(d,(48,120),"Soda 小苏打",font(True,44),PAPER)
    txt(d,(48,182),"经营 · 助手 · 阅读",font(False,26),MINT)
    for i,t in enumerate(["工作台","小工具","阅读 RSS","主题中心","设置"]):
        y=270+i*104
        rr(d,[40,y,330,y+80],24,fill=(16,42,32))
        txt(d,(70,y+40),t,font(False,32),PAPER,anchor="lm")
    # floating main card shrunk right
    rr(d,[356,150,592,1090],44,fill=PAPER)
    txt(d,(392,196),"今天",font(True,44),INK)
    rr(d,[388,270,560,440],28,fill=DEEP)
    txt(d,(412,300),"营业额",font(False,24),(169,189,178))
    txt(d,(412,340),"¥3,286",font(True,52),PAPER)
    for i in range(3):
        y=486+i*128; rr(d,[388,y,560,y+100],24,fill=WHITE,outline=LINE,width=2)
    rr(d,[392,1000,556,1064],32,fill=WHITE,outline=LINE,width=2)
    d.ellipse([452,1012,496,1056],fill=BRAND)
    img.save(f"{OUT}/soda-sidebar.png")

def report():
    img,d = phone()
    txt(d,(48,104),"经营报告",font(True,52),INK)
    rr(d,[40,190,580,430],40,fill=WHITE,outline=LINE,width=2)
    txt(d,(76,222),"本月毛利",font(False,30),MUT)
    txt(d,(76,264),"¥ 28,540",font(True,72),INK)
    txt(d,(76,362),"收入 ¥86,200 · 成本 ¥57,660",font(False,28),MUT)
    # bars
    base=880
    for i,hh in enumerate([180,260,220,340,300,420]):
        x=76+i*82; col=BRAND if i==5 else MINT
        rr(d,[x,base-hh,x+52,base],16,fill=col)
    d.line([56,base,564,base],fill=LINE,width=4)
    for i,(t,v) in enumerate([("经营净额","¥19,860"),("样本天数","24 天")]):
        y=930+i*0; x=40+i*282
        rr(d,[x,y,x+258,y+120],28,fill=SOFT)
        txt(d,(x+28,y+22),t,font(False,26),MUT); txt(d,(x+28,y+58),v,font(True,38),INK)
    tabbar(d,620,1240)
    img.save(f"{OUT}/soda-report.png")

def style_board():
    W,H=1240,760
    img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
    styles=[("Apple HIG",PAPER,INK,BRAND,WHITE),("深墨绿",DEEP,PAPER,MINT,(16,42,32)),
            ("Linear 风",(13,15,20),(240,242,245),(140,150,255),(26,29,38)),
            ("瑞士网格",(255,255,255),(10,10,10),(220,60,40),(255,255,255))]
    for i,(name,bg,fg,acc,card) in enumerate(styles):
        x=30+i*305
        rr(d,[x,30,x+275,640],36,fill=bg,outline=LINE,width=2)
        txt(d,(x+28,66),"今天",font(True,40),fg)
        rr(d,[x+28,140,x+247,300],24,fill=card,outline=LINE,width=2)
        txt(d,(x+52,168),"营业额",font(False,24),MUT)
        txt(d,(x+52,204),"¥3,286",font(True,48),fg)
        for j in range(3):
            y=330+j*86; rr(d,[x+28,y,x+247,y+64],18,fill=card,outline=LINE,width=2)
            d.ellipse([x+48,y+18,x+76,y+46],fill=acc)
        rr(d,[x+28,596,x+247,616],10,fill=acc)
        txt(d,(x+137,676),name,font(True,30),INK,anchor="ma")
    img.save(f"{OUT}/style-board.png")

def icon_set():
    W,H=1240,620
    img=Image.new("RGB",(W,H),WHITE); d=ImageDraw.Draw(img)
    names=["home","check","calendar","chart","plus","search","mic","settings"]
    for row,(bg,fg) in enumerate([(WHITE,INK),(DEEP,PAPER)]):
        y0=30+row*300
        rr(d,[30,y0,W-30,y0+260],32,fill=bg,outline=LINE,width=2)
        for i,name in enumerate(names):
            cx=120+i*145; cy=y0+104; r=44; wdt=11
            if name=="home":
                d.line([cx-r,cy,cx,cy-r,cx+r,cy],fill=fg,width=wdt,joint="curve")
                d.rectangle([cx-r+12,cy-6,cx+r-12,cy+r],outline=fg,width=wdt)
            elif name=="check":
                d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=fg,width=wdt)
                d.line([cx-22,cy,cx-6,cy+18,cx+26,cy-20],fill=BRAND if row==0 else MINT,width=wdt,joint="curve")
            elif name=="calendar":
                rr(d,[cx-r,cy-r+8,cx+r,cy+r],14,outline=fg,width=wdt)
                d.line([cx-r,cy-14,cx+r,cy-14],fill=fg,width=wdt)
            elif name=="chart":
                for j,hh in enumerate([34,58,82]):
                    x=cx-38+j*32; d.line([x,cy+42,x,cy+42-hh],fill=fg,width=16)
            elif name=="plus":
                d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=BRAND)
                d.line([cx,cy-24,cx,cy+24],fill=WHITE,width=wdt)
                d.line([cx-24,cy,cx+24,cy],fill=WHITE,width=wdt)
            elif name=="search":
                d.ellipse([cx-r,cy-r,cx+22,cy+22],outline=fg,width=wdt)
                d.line([cx+16,cy+16,cx+r,cy+r],fill=fg,width=wdt)
            elif name=="mic":
                rr(d,[cx-20,cy-r,cx+20,cy+18],20,outline=fg,width=wdt)
                d.arc([cx-36,cy-24,cx+36,cy+40],0,180,fill=fg,width=wdt)
                d.line([cx,cy+40,cx,cy+r],fill=fg,width=wdt)
            else:
                d.ellipse([cx-18,cy-18,cx+18,cy+18],outline=fg,width=wdt)
                for k in range(8):
                    a=k*math.pi/4
                    d.line([cx+30*math.cos(a),cy+30*math.sin(a),cx+46*math.cos(a),cy+46*math.sin(a)],fill=fg,width=wdt)
            txt(d,(cx,y0+196),name,font(False,24),MUT if row==0 else (169,189,178),anchor="ma")
    img.save(f"{OUT}/icon-set.png")

home(); sidebar(); report(); style_board(); icon_set()
print("images:", sorted(os.listdir(OUT)))

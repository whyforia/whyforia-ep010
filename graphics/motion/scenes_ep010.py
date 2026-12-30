"""Whyforia ep. 010 (411 DAYS): every shot. House rules: hands rest unless the scene needs them, objects are held, every
screen shows something, nothing floats, heads never cut, every cut is a new drawing, no shot over 5 s."""
import math
import touch as _t
from touch import *
from touch import P, K, TAU, hx, line, circle, ellipse, outline
from scenes_ep008 import _STAMPS
SHOTS={}
def shot(lid,part=0):
    def deco(fn):
        def run(ctx,t,d):
            del _STAMPS[:]; untilt(); z=1+(0 if lid=='end' else .022*clamp(t/max(.1,d))); ctx.save(); ctx.translate(960,540); ctx.scale(z,z); ctx.translate(-960,-540); fn(ctx,t,d); ctx.restore()
            for a in _STAMPS: chapter(ctx,*a)
            del _STAMPS[:]; untilt()
        SHOTS[(lid,part)]=run; return fn
    return deco
def tears(c,x,y,s,t,n=1):
    for q in((-1,1) if n>1 else (1,)): u=(t*.42+(.4 if q<0 else 0))%1; ellipse(c,x+q*46*s,y+(20+92*u)*s,8*s,12*s,hexc("9FD8FF"),INK,4)
def hd(key,feet,s): return feet+(-P.CAST[key]["h"]+135)*s
def face(c,key,t,mood,look=(0,0),y=1500,s=1.25,x=960,talk=False,tear=0): person(c,key,x,y,s,mood=mood,look=look,t=t,talk=talk); tear and tears(c,x,hd(key,y,s)+10*s,s,t,tear)
# ------------------------------------------------------------------------------------------------ a
@shot("a0")
def _(c,t,d): train(c,t); ruthlean(c,t,dm="oh",dl=(-.1,-.1)); pole(c,1420)
@shot("a1")
def _(c,t,d): grad(c,hexc("2A3558"),hexc("4A5F88"),0,H); [circle(c,(i*430-t*520)%2300-150,210+(i%3)*90,16,hexc("FFDFA0"),None,a=.7) for i in range(6)]; ruthlean(c,t,x=730,y=1130,s=1.12,dm="flat",dl=(-.45,.25),bag=False)
@shot("a2")
def _(c,t,d): train(c,t,stop=ease_in_out(clamp((t-.5)/(d-.4)))*-1500,ad=False); ruthlean(c,t,dm="worried",dl=(.1,-.45)); T(c,"",0,0)
@shot("a2",1)
def _(c,t,d): grad(c,hexc("0B1330"),hexc("16204A"),0,H); X=960-ease_in(clamp(t/d))*1300; rrect(c,X-520,300,1040,250,14); fillstroke(c,hexc("1F6F78"),10); T(c,"YOUR STOP",X,478,190,WHITE,face="Bebas Neue",bold=False); glowc(c,X,300,700,hexc("FFF3C4"),.3); [line(c,(i*330-t*1500)%2300-200,120+i*110,(i*330-t*1500)%2300+150,120+i*110,hexc("FFDFA0"),6,.5) for i in range(9)]
@shot("a3")
def _(c,t,d): grad(c,hexc("3A86A2"),hexc("27607A"),0,H); s=SKIN["danj"]; forearm(c,960,1180,960,560,s,190,hexc("39465F")); openhand(c,960,560,1.25,s,0); [K.line(c,[(620+q*60+14*math.sin(t*6+k*.9),760-k*46) for k in range(7)],8,WHITE,.7) for q in range(2)]; [K.line(c,[(1240+q*60+14*math.sin(t*6+k*.9),760-k*46) for k in range(7)],8,WHITE,.7) for q in range(2)]; T(c,"pins and needles",480,300,64,WHITE)
@shot("a3",1)
def _(c,t,d):
    train(c,t,seat=True); ruthlean(c,t,dm="flat",dl=(.4,.55)); j=6*math.sin(t*46); c.save(); c.translate(1290+j,640); rrect(c,-52,-96,104,186,18); fillstroke(c,hexc("20263F"),7); T(c,"SAM",0,-20,40,WHITE); circle(c,-22,50,17,LOSE,INK,4); circle(c,22,50,17,LUCK,INK,4); c.restore(); [line(c,1290+q*88,580-i*28,1290+q*(122+i*10),560-i*34,WHITE,7) for q in(-1,1) for i in range(2)]
@shot("a4")
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("5B3F6E"),0,H); glowc(c,900,560,800,WARM,.45); ruthlean(c,t,x=720,y=1250,s=1.26,dm="sad",dl=(-.2,.1),bag=False)
@shot("a4",1)
def _(c,t,d): grad(c,hexc("141B3A"),hexc("2A2250"),0,H); glowc(c,960,540,800,AMB2,.25); n=run(380,411,t,d,.02,.55); cnt(c,n,x=960-1.0*368*2.4/2,y=420,s=2.4)
@shot("a5")
def _(c,t,d): flat10(c,t); person(c,"dan",960,1010,.78,mood="flat",look=(.1,.1),t=t); 
@shot("a5",1)
def _(c,t,d): street(c,t,"day"); walker(c,"dan",t,d,700,1150,1000,.70,mood="smile",look=(.3,0))
@shot("a5",2)
def _(c,t,d): airport(c,t); X=run(700,1260,t,d,0,1); suitcase(c,X-190,1010,.72); person(c,"dan",X,1000,.72,mood="smile",look=(.3,0),t=t)
@shot("a6")
def _(c,t,d): grad(c,hexc("0E1430"),hexc("22305E"),0,H); u=clamp(t/d); [ (rrect(c,250+i*250,330,190,300,14),fillstroke(c,hexc("FFE1A0") if u*7.4<6-i else hexc("2A3358"),8),(u*7.4<6-i) and glowc(c,345+i*250,480,240,AMB2,.3)) for i in range(6)]; c.rectangle(0,760,W,320); rgba(c,hexc("0B1026")); c.fill(); line(c,0,760,W,760,INK,8)
# ------------------------------------------------------------------------------------------------ b
@shot("b0")
def _(c,t,d): airport(c,t); backhug(c,"momh","dan",960,1010,.76,t,"smile","smile"); suitcase(c,1300,1010,.76); chap(t,d,1,"DAY ZERO",LUCK2)
@shot("b0",1)
def _(c,t,d): grad(c,hexc("BBD3E2"),hexc("E9F3F8"),0,H); backhug(c,"momh","dan",960,1420,1.12,t,"sleep" if t>.6 else "smile","worried")
@shot("b1")
def _(c,t,d): airport(c,t); person(c,"momh",820,1010,.80,mood="smile",look=(.5,-.05),t=t,talk=t<d*.8); person(c,"dan",1160,1010,.80,mood="smile",look=(-.5,.05),t=t)
@shot("b2")
def _(c,t,d): airport(c,t); [person(c,k,x,880,.46,mood="flat",look=(.4 if x<900 else -.4,.1),t=t+i) for i,(k,x) in enumerate((("guest2",330),("coll3",560),("coll2",1500)))]; backhug(c,"momh","dan",1010,1040,.80,t,"smile","worried" if int(t*3)%2 else "flat")
@shot("b3")
def _(c,t,d): u=ease_in_out(clamp((t-.3)/(d*.4))); airport(c,t); person(c,"momh",860-60*u,1010,.80,mood="smile" if u<.5 else "flat",look=(.5,0),t=t,pose="hold" if u>.2 else "stand"); person(c,"dan",1070+190*u,1010,.80,mood="smile",look=(-.3 if u<.8 else .6,0),t=t)
@shot("b3",1)
def _(c,t,d): grad(c,hexc("BBD3E2"),hexc("F3E3C2"),0,H); sk=SKIN["momh"]; u=ease_out(clamp(t/(d*.6))); X=560-60*u; openhand(c,X,1010,1.35,sk,.10,sleeve=hexc("E07A5F")); openhand(c,1240+330*u,1010-40*u,1.35,SKIN["dan"],-.12-.2*u,sleeve=hexc("4F7CAC")); T(c,"HE LETS GO FIRST",960,170,120,NAV,face="Bebas Neue",bold=False)
@shot("b4")
def _(c,t,d): airport(c,t); k=int(t*2.6)%2 if t<1.6 else 0; backhug(c,"sam","dan",970,1010,.80,t,"grin","grin",.2); (t<1.7 and k) and [line(c,1230+20*math.cos(a),420+20*math.sin(a),1230+70*math.cos(a),420+70*math.sin(a),INK,9) for a in(-.9,-.3,.3)]
@shot("b4",1)
def _(c,t,d): airport(c,t); person(c,"sam",800,1010,.80,mood="flat",look=(.5,.1),t=t); person(c,"dan",1160,1010,.80,mood="flat",look=(-.5,.1),t=t); [ (circle(c,x+(-1)**i*0,250+0,9+5*math.sin(t*4-i),INK)) for i,x in enumerate((900,980,1060))]
@shot("b5")
def _(c,t,d): airport(c,t); person(c,"sam",760,1010,.80,pose="wave",mood="grin",look=(.5,0),t=t,talk=t<d*.75); X=1180+60*t; suitcase(c,X-180,1010,.74); person(c,"dan",X,1000,.78,mood="smile",look=(-.4,0),t=t)
@shot("b6")
def _(c,t,d): street(c,t,"dusk"); person(c,"dan",820,1010,.70,mood="smile",look=(.2,-.3),t=t); suitcase(c,1000,1010,.66); cnt(c,1)
@shot("b6",1)
def _(c,t,d): wall(c,hexc("6F7FA8"),hexc("7888B0")); floor(c,hexc("5C5F78")); frontdoor(c,t); person(c,"dan",700,1010,.80,mood="flat",look=(.6,-.1),t=t); cnt(c,1)
@shot("b6",2)
def _(c,t,d): grad(c,hexc("3E7C74"),hexc("2C5C58"),0,H); rrect(c,640,130,640,820,40); fillstroke(c,hexc("2B3350"),12); [ (circle(c,790+(i%3)*170,330+(i//3)*170,62,hexc("9FE8FF") if int(t*3.4)%9==i else hexc("55618A"),INK,8),T(c,str(i+1),790+(i%3)*170,354+(i//3)*170,64,INK if int(t*3.4)%9==i else WHITE)) for i in range(9)]; T(c,"NO KNOCKING NEEDED",960,890,50,hexc("9FE8FF"),face="Bebas Neue",bold=False); cnt(c,2)
@shot("b7")
def _(c,t,d): flat10(c,t,"day",box=True); laptop(c,t,lambda x,y,w,h: rects(c,t,["coll","coll2","coll3","dan"],x+50,y+50,w-100,h-100,talk=0),y=880,s=.95); table(c,900,hexc("A9744A")); cnt(c,8)
@shot("b7",1)
def _(c,t,d): grad(c,hexc("39466E"),hexc("222B4A"),0,H); rects(c,t,["coll","coll2","coll3","dan","guest1","guest2"],talk=int(t*1.2)%3,mine=3); cnt(c,12)
@shot("b8")
def _(c,t,d): grad(c,hexc("39466E"),hexc("222B4A"),0,H); rects(c,t,["coll","coll2","coll3","dan","guest1","guest2"],wave=True,mine=3); cnt(c,19)
# ------------------------------------------------------------------------------------------------ c
@shot("c0")
def _(c,t,d): flat10(c,t,"day",box=False); sofa(c,960,740); seated(c,"dan",960,740,.64,pose="phone",mood="smile",look=(.05,.5),t=t); chap(t,d,2,"NINETY SECONDS",LUCK2); cnt(c,30)
@shot("c1")
def _(c,t,d): wall(c,hexc("6F7FA8"),hexc("7888B0")); floor(c,hexc("5C5F78")); frontdoor(c,t,code=False); [ (line(c,1190+i*44,470-i*30,1240+i*54,430-i*36,INK,12)) for i in range(3) if int(t*5)%4!=3]; T(c,"KNOCK KNOCK",1440,330,90,PAPER,face="Bebas Neue",bold=False) if t<d*.8 else None; cnt(c,31)
@shot("c1",1)
def _(c,t,d): wall(c,hexc("8894B8"),hexc("929EC2")); floor(c,hexc("6B6E88")); frontdoor(c,t,op=1,code=True); person(c,"dan",960,900,.60,mood="flat",look=(0,.7),t=t); c.save(); c.translate(960,1000); c.scale(.62,.62); P.bag(c,0,-150,1.05); c.restore(); cnt(c,31)
@shot("c2")
def _(c,t,d): grad(c,hexc("FFE3A8"),hexc("E9B877"),0,H); person(c,"dan",960,1480,1.18,mood="smile",look=(.5,0),t=t,talk=t<d*.8); cnt(c,31)
@shot("c3")
def _(c,t,d):
    wall(c,hexc("8894B8"),hexc("929EC2")); floor(c,hexc("6B6E88")); u=ease_in_out(clamp((t-.3)/(d*.6))); rrect(c,1080,170,460,692,8); fillstroke(c,hexc("3B4260"),9); c.save(); c.rectangle(1100,190,420,672); c.clip(); c.rectangle(1100,190,420,672); rgba(c,hexc("FFF3D0")); c.fill(); [ (rrect(c,1100+q*210+(-210*(1-u) if q==0 else 210*(1-u)),190,210,672,0),fillstroke(c,hexc("B9C2D6"),7)) for q in(0,1)]; c.restore(); T(c,"▼" if False else "3",1310,150,56,LUCK2,face="Bebas Neue",bold=False); person(c,"dan",640,1010,.78,mood="smile" if u<.7 else "flat",look=(.6,0),t=t); cnt(c,31)
def checkout(c,t,x,k=0): rrect(c,x-150,330,300,300,20); fillstroke(c,hexc("2B3350"),9); rrect(c,x-126,354,252,220,10); fillstroke(c,hexc("9FE8FF"),6); T(c,"THANK YOU",x,450,50,NAV,face="Bebas Neue",bold=False); T(c,"NEXT",x,520,44,NAV,face="Bebas Neue",bold=False); rrect(c,x-180,630,360,232,14); fillstroke(c,hexc("C9D1E0"),8); circle(c,x,350-34,18,LUCK if int(t*2+k)%2 else hexc("2F6E48"),INK,5)
@shot("c4")
def _(c,t,d): wall(c,hexc("E8EDF5"),hexc("DCE3EE")); floor(c,hexc("B9C2D6")); [checkout(c,t,x,i) for i,x in enumerate((420,960,1500))]; person(c,"dan",690,1030,.70,pose="bags",mood="flat",look=(.4,.1),t=t); cnt(c,38)
@shot("c4",1)
def _(c,t,d):
    wall(c,hexc("4B2E4E"),hexc("573659")); table(c,760,hexc("8A5A3A")); r=random.Random(4); rrect(c,760,330,400,460,18); fillstroke(c,WHITE,9)
    for i in range(9):
        for j in range(9):
            if r.random()>.45 or (i<3 and j<3) or (i>5 and j<3) or (i<3 and j>5): c.rectangle(805+i*35,370+j*35,34,34); rgba(c,INK); c.fill()
    T(c,"SCAN TO ORDER",960,756,54,INK,face="Bebas Neue",bold=False); cnt(c,44)
@shot("c4",2)
def _(c,t,d):
    wall(c,hexc("2F3550"),hexc("363D5C")); floor(c,hexc("3B3F55"))
    for i,k in enumerate(("coll2","coll3","dan","guest2","coll")):
        x=250+i*355; b=abs(math.sin(t*5+i*1.1)); rrect(c,x-120,880,240,60,14); fillstroke(c,hexc("20263F"),8); line(c,x-130,520,x+130,520,hexc("9AA3B5"),14); person(c,k,x,890-12*b,.58,mood="flat",look=(0,.05),t=t+i); hy_=hd(k,890-12*b,.58); c.new_path(); c.arc(x,hy_,86,math.pi,TAU); outline(c,12); c.stroke(); [ (rrect(c,x+q*86-16,hy_-22,32,56,12),fillstroke(c,LOSE if i%2 else hexc("9FE8FF"),6)) for q in(-1,1)]
    cnt(c,52)
@shot("c5")
def _(c,t,d): grad(c,hexc("1E3A3A"),hexc("0F2424"),0,H); glowc(c,960,520,800,LUCK,.3); circle(c,960,520,330,hexc("FFF6E5"),INK,14); [line(c,960+280*math.cos(i*TAU/12),520+280*math.sin(i*TAU/12),960+310*math.cos(i*TAU/12),520+310*math.sin(i*TAU/12),INK,10) for i in range(12)]; a=-math.pi/2+TAU*.25*run(0,1,t,d,.05,.7)*1; c.new_path(); c.move_to(960,520); c.arc(960,520,270,-math.pi/2,-math.pi/2+max(.02,TAU*run(0,1,t,d,.05,.75))); c.close_path(); rgba(c,LUCK,.55); c.fill(); line(c,960,520,960+240*math.cos(-math.pi/2+TAU*run(0,1,t,d,.05,.75)),520+240*math.sin(-math.pi/2+TAU*run(0,1,t,d,.05,.75)),INK,16); T(c,"+90 SECONDS SAVED",960,985,110,LUCK2,face="Bebas Neue",bold=False)
@shot("c6")
def _(c,t,d): grad(c,hexc("1E3A3A"),hexc("0F2424"),0,H); r=random.Random(8); n=26; [circle(c,960+(r.uniform(-1,1))*(90+260*(j/n)),300+j*22+40*math.sin(t+j)*0+r.uniform(0,30)+t*18,14+r.random()*8,hexc("FFC56B"),INK,4) for j in range(n)]; T(c,"?",960,420,300,WHITE,face="Bebas Neue",bold=False,a=.9)
@shot("c7")
def _(c,t,d): grad(c,hexc("FFD9A0"),hexc("F0A46B"),0,H); glowc(c,960,560,620,WHITE,.4); u=ease_in_out(clamp(t/(d*.5))); c.save(); c.translate(900-230*(1-u),470); strokehand(c,60,0,1.15,SKIN["coll2"],hexc("8E6BBF"),2.95); c.restore(); openhand(c,1240,760,1.35,SKIN["dan"],-1.25,sleeve=hexc("4F7CAC")); [circle(c,1000+i*44,566-i*6,28,LUCK2,INK,6) for i in range(3)]
@shot("c7",1)
def _(c,t,d): street(c,t,"day"); [person(c,k,(x+t*z)%2300-180,900,.54,mood="flat",look=(.1,0),t=t+i) for i,(k,x,z) in enumerate((("guest1",200,60),("guest2",560,-50),("coll3",1500,-60),("coll",1800,40)))]; b=clamp(t/(d*.4)); person(c,"coll2",960+210-60*ease_in(b),1040,.76,mood="oh" if b>=1 else "flat",look=(-.4,0),t=t); person(c,"dan",800+20*ease_in(b),1040,.76,mood="oh" if b>=1 else "flat",look=(.4,0),t=t); b>=1 and [line(c,985+30*math.cos(a),470+30*math.sin(a),985+86*math.cos(a),470+86*math.sin(a),LUCK2,11) for a in(-2.2,-1.57,-.95)]
@shot("c7",2)
def _(c,t,d): grad(c,hexc("FFD9A0"),hexc("F0A46B"),0,H); forearm(c,-80,640,1200,640,hexc("4F7CAC"),250); openhand(c,1240,640,1.3,SKIN["dan"],1.57); u=ease_out(clamp(t/(d*.4))); strokehand(c,640+0,560-300*(1-u),1.5,SKIN["coll3"],hexc("E0607E"),-.9); T(c,"“SORRY!”",1330,250,120,WHITE,face="Bebas Neue",bold=False)
@shot("c8")
def _(c,t,d): flat10(c,t,"night",cold=True,box=False); person(c,"dan",1010,1010,.80,mood="worried",look=(.4,.1),t=t+0,pose="clap"); cnt(c,60)
@shot("c8",1)
def _(c,t,d): grad(c,hexc("3E4E74"),hexc("2A3558"),0,H); rrect(c,560,140,800,800,60); fillstroke(c,hexc("F4F7FA"),12); circle(c,960,540,290,hexc("DDE5EF"),INK,12); v=run(19,26,t,d); a=math.pi*.75+math.pi*1.5*(v-10)/20; c.new_path(); c.arc(960,540,250,math.pi*.75,a); rgba(c,WARM); c.set_line_width(34); c.stroke(); T(c,f"{v:.0f}°",960,610,190,NAV,face="Bebas Neue",bold=False); line(c,960+190*math.cos(a),540+190*math.sin(a),960+240*math.cos(a),540+240*math.sin(a),INK,18); cnt(c,60)
@shot("c9")
def _(c,t,d): flat10(c,t,"night",cold=True,box=False,heat=True); sofa(c,960,740); seated(c,"dan",960,740,.64,mood="sad",look=(.3,.15),t=t); c.new_path(); c.move_to(770,640); c.curve_to(830,560,1090,560,1150,640); c.line_to(1180,850); c.line_to(740,850); c.close_path(); fillstroke(c,hexc("B9B4F0"),8); [line(c,800+i*90,660,780+i*100,840,hexc("8E88D6"),7) for i in range(4)]; cnt(c,61)
# ------------------------------------------------------------------------------------------------ d
@shot("d0")
def _(c,t,d): skinbg(c,t); c.new_path(); c.arc(960,620,330+8*math.sin(t*2),0,TAU); outline(c,16); c.stroke(); c.save(); c.translate(1195,855); c.rotate(.8); rrect(c,0,-34,420,68,30); fillstroke(c,hexc("6B4030"),10); c.restore(); nerve(c,[(760+i*20,640+40*math.sin(i*.6)) for i in range(21)],hexc("FFE1A0"),14,t,.35,2); chap(t,d,3,"THE SLOW NERVES",WARM)
FAST=[(80+i*90,480) for i in range(21)]
def body3(c,t,ic): 
    grad(c,hexc("26315C"),hexc("141B3A"),0,H); nerve(c,[(-40,560),(700,560),(1200,560),(1960,560)],hexc("4DB7FF"),20,t,1.5,4); circle(c,960,560,250,hexc("F6CDA9"),INK,12)
@shot("d1")
def _(c,t,d): body3(c,t,0); [K.line(c,[(900+i*60+10*math.sin(t*8+q),640-q*34) for q in range(6)],16,CORAL) for i in range(3)]; T(c,"HOT",960,960,170,CORAL,face="Bebas Neue",bold=False)
@shot("d1",1)
def _(c,t,d): body3(c,t,1); c.save(); c.translate(960,560-30*abs(math.sin(t*6))); c.new_path(); c.move_to(0,90); c.line_to(-46,-120); c.line_to(46,-120); c.close_path(); fillstroke(c,hexc("DDE6EE"),10); c.restore(); T(c,"SHARP. NOW.",960,960,170,hexc("9FE8FF"),face="Bebas Neue",bold=False)
@shot("d2")
def _(c,t,d): grad(c,hexc("4A2B45"),hexc("2A1730"),0,H); nerve(c,[(-40+i*50,560+70*math.sin(i*.42)) for i in range(42)],WARM,20,t,.10,3); T(c,"SLOW",960,300,190,WARM,face="Bebas Neue",bold=False)
@shot("d2",1)
def _(c,t,d):
    grad(c,hexc("4A2B45"),hexc("2A1730"),0,H); nerve(c,[(-40+i*50,860+40*math.sin(i*.42)) for i in range(42)],WARM,20,t,.10,3)
    for i,(x,s) in enumerate(((480,"A CAT?"),(960,"A SCARF?"),(1440,"NO IDEA"))): k=clamp((t-.25-i*.5)/.3); k>0 and (circle(c,x,470,190*ease_out(k),hexc("FFF6E5"),INK,10),T(c,s,x,492,64,NAV,face="Bebas Neue",bold=False))
@shot("d3")
def _(c,t,d):
    grad(c,hexc("F2A66B"),hexc("A9566B"),0,H); forearm(c,-80,690,1480,690,SKIN["dan"],250,hexc("4F7CAC")); openhand(c,1500,690,1.45,SKIN["dan"],1.57); u=clamp(t/d); X=1250-420*u; [line(c,X+80,560+i*36,1330,560+i*36,hexc("FFE3A8"),9,.6) for i in range(5)]; strokehand(c,X,600,1.5,SKIN["momh"],hexc("E07A5F"),-.35)
@shot("d3",1)
def _(c,t,d):
    grad(c,hexc("F2A66B"),hexc("A9566B"),0,H); forearm(c,-80,560,1480,560,SKIN["dan"],220,hexc("4F7CAC")); openhand(c,1500,560,1.28,SKIN["dan"],1.57); [ (line(c,500+i*150,730,500+i*150,790 if i%2 else 820,INK,9),T(c,str(i),500+i*150,880,56,NAV)) for i in range(7)]; line(c,500,730,1400,730,INK,10); u=clamp(t/d); strokehand(c,560+470*u,470,1.05,SKIN["momh"],hexc("E07A5F"),-1.25); T(c,"3 CM PER SECOND",960,1010,110,WHITE,face="Bebas Neue",bold=False)
@shot("d4")
def _(c,t,d): wall(c,hexc("F3C9A5"),hexc("F0BF97")); floor(c,hexc("B98662")); window(c,t,1320,180,360,320,sky="night",curtains=.3); sofa(c,960,720,620,hexc("8E6BBF")); seated(c,"maya24",960,720,.72,pose="hold_baby",mood="smile",look=(.2,.6),t=t,carry="asleep"); [K.line(c,[(1190+30*i,400-i*60+q*8-t*14) for q in range(3)],6,WHITE,.0) for i in range(1)]
@shot("d4",1)
def _(c,t,d): grad(c,hexc("BFE6FF"),hexc("8FC4E8"),0,H); rrect(c,-60,430,1700,560,240); fillstroke(c,hexc("E9F6FF"),10); forearm(c,240,700,1130,700,SKIN["leo1"] if "leo1" in SKIN else hexc("F4CBA8"),210); circle(c,1170,700,104,hexc("F4CBA8"),INK,9); [ (rrect(c,1200,630+i*42,90,38,19),fillstroke(c,hexc("F4CBA8"),7)) for i in range(4)]; u=(math.sin(t*.9-1.4)+1)/2; strokehand(c,520+440*u,610,1.25,SKIN["maya24"],hexc("FF8F6B"),-.8)
@shot("d5")
def _(c,t,d): grad(c,hexc("5B3F6E"),hexc("2A1730"),0,H); r=clamp(t/(d*.8)); glowc(c,960,640,1000*r+100,WARM,.55); person(c,"dan",960,1340,1.02,mood="sleep",look=(0,0),t=t); nerve(c,[(960+110*math.sin(i*.35)*(1 if i%2 else 1),1080-i*26) for i in range(18)],LUCK2,10,t,.5,3) if False else None
@shot("d5",1)
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("A9566B"),0,H); glowc(c,960,520,900,WHITE,.35); big(c,t,"SAFE.",960,650,420,WHITE,at=.05)
@shot("d6")
def _(c,t,d): grad(c,hexc("22305E"),hexc("141B3A"),0,H); nerve(c,[(-40+i*50,420+50*math.sin(i*.42)) for i in range(42)],mix(WARM,hexc("55618A"),clamp(t/d)),18,t if t<d*.4 else None,.10,3); T(c,"no alarm",960,800,120,hexc("8FA3D8"))
@shot("d6",1)
def _(c,t,d): flat10(c,t,"night",box=False); person(c,"dan",960,1010,.80,mood="worried",look=(0,.55),t=t,pose="test" if False else "hold"); j=8*math.sin(t*22); [K.line(c,[(1130+k*36+j,620+q*20+10*math.sin(q+t*8)) for q in range(5)],10,CORAL) for k in range(3)]; T(c,"GRRR",1330,520,100,CORAL,face="Bebas Neue",bold=False); cnt(c,120)
@shot("d6",2)
def _(c,t,d): grad(c,hexc("2C3A66"),hexc("1A2346"),0,H); forearm(c,-80,620,1300,620,mix(SKIN["dan"],hexc("7FA6D9"),.30*clamp(t/(d*.6))),230,hexc("4F7CAC")); openhand(c,1320,620,1.25,mix(SKIN["dan"],hexc("7FA6D9"),.30*clamp(t/(d*.6))),1.57); T(c,". . .",960,330,150,hexc("8FA3D8"))
@shot("d7")
def _(c,t,d):
    wall(c,hexc("28335C"),hexc("2D3963"),900); floor(c,hexc("4B3F4A"),900); window(c,t,1380,130,360,320,sky="night"); y=6*math.sin(t*1.4); rrect(c,300,640,1320,250,30); fillstroke(c,hexc("8A6A52"),9); rrect(c,330,560,1260,180,50); fillstroke(c,hexc("E9EEF6"),9); rrect(c,370,480,360,150,60); fillstroke(c,WHITE,9)
    c.save(); c.translate(590,500); c.rotate(-1.25); P.head(c,P.CAST["danp"],mood="sleep",look=(0,0),t=t); c.restore()
    c.save(); c.translate(1010,470+y); c.rotate(.10); rrect(c,-250,-64,500,124,54); fillstroke(c,hexc("FFD27A"),9); c.restore()
    c.new_path(); c.move_to(700,700); c.curve_to(760,470+y,980,440+y,1200,500+y); c.curve_to(1420,540,1540,600,1600,720); c.line_to(1600,790); c.line_to(690,790); c.close_path(); fillstroke(c,hexc("5C7BC9"),10); [K.line(c,[(860+i*200,520+y+i*14),(840+i*200,770)],7,hexc("4766B0")) for i in range(3)]
    cnt(c,140)
@shot("d7",1)
def _(c,t,d): grad(c,hexc("28335C"),hexc("1A2346"),0,H); glowc(c,1300,200,700,GLOW,.18); c.save(); c.translate(900,760); c.rotate(-.05); rrect(c,-760,-330,1520,900,150); fillstroke(c,hexc("DCE4F2"),12); c.restore(); c.save(); c.translate(900,560); c.scale(2.1,2.1); c.rotate(-.12); P.head(c,P.CAST["danp"],mood="sad",look=(.5,.3),t=t); c.restore(); cnt(c,141)
@shot("d8")
def _(c,t,d):
    wall(c,hexc("7FB4C9"),None,H,False); [line(c,0,i*120,W,i*120,hexc("6AA0B6"),5) for i in range(10)]; [line(c,i*160,0,i*160,H,hexc("6AA0B6"),5) for i in range(13)]; line(c,960,0,960,96,INK,24); rrect(c,840,84,240,44,20); fillstroke(c,hexc("C9D1E0"),9); person(c,"danb",960,1480,1.10,mood="sleep",look=(0,0),t=t); r=random.Random(2)
    [line(c,x,130+((t*1100+o)%950),x+(x-960)*.02,190+((t*1100+o)%950),WHITE,6,.75) for x,o in((r.uniform(760,1160),r.uniform(0,950)) for _ in range(46))]; k=clamp(t/(d*.7)); [K.line(c,[(420+i*360+20*math.sin(t*2+q+i),900-q*60) for q in range(9)],26,WHITE,.4*(1-k)) for i in range(4)]; cnt(c,148)
# ------------------------------------------------------------------------------------------------ e
@shot("e0")
def _(c,t,d): grad(c,hexc("5A6B92"),hexc("A9B8D4"),0,760); skyline(c,t,760,seed=4,col=hexc("3B4A70"),lit=.5); c.rectangle(0,760,W,320); rgba(c,hexc("EAF1FA")); c.fill(); line(c,0,760,W,760,INK,8); snowwin(c,t,110); chap(t,d,4,"CHRISTMAS",CORAL); cnt(c,203)
@shot("e0",1)
def _(c,t,d): airport(c,t); c.rectangle(0,0,W,H); rgba(c,hexc("22305E"),.35); c.fill(); rrect(c,380,150,1160,520,20); fillstroke(c,hexc("0B1026"),12); [ (T(c,a,440,260+i*96,66,LUCK2,"left",face="Space Mono"),T(c,"CANCELLED",1480,260+i*96,66,LOSE if (int(t*3)+i)%5 else hexc("7A1E2A"),"right",face="Space Mono")) for i,a in enumerate(("OSLO","MADRID","HOME","ROME"))]; person(c,"dan",960,1290,.62,mood="sad",look=(0,-.5),t=t,allow_cut=True); cnt(c,203)
def videocall(c,x,y,w,h,key,t,mood="smile",talk=False,bg="C95B4B",look=(0,.05)):
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.rectangle(x,y,w,h); rgba(c,hexc(bg)); c.fill(); s=h/900; c.new_path(); c.move_to(x+w*.86,y+h*.30); c.line_to(x+w*.74,y+h); c.line_to(x+w*.98,y+h); c.close_path(); fillstroke(c,hexc("2F7A4C"),6); [circle(c,x+w*(.86+.05*math.sin(i*2)),y+h*(.5+.12*i),9,LUCK2 if (int(t*2)+i)%2 else CORAL) for i in range(4)]; P.person(c,key,x+w*.45,y+h*.12+P.CAST[key]["h"]*s,s,mood=mood,look=look,t=t,talk=talk); c.restore()
@shot("e1")
def _(c,t,d): flat10(c,t,"grey",box=False); table(c,900); laptop(c,t,lambda x,y,w,h: videocall(c,x,y,w,h,"momh",t,"smile",t<d*.85),y=930,s=1.05); cnt(c,203)
@shot("e2")
def _(c,t,d): grad(c,hexc("2A3358"),hexc("141B3A"),0,H); videocall(c,240,60,1440,900,"momh",t,"smile",False,look=(.4,.35)); rrect(c,240,60,1440,900,10); outline(c,20); c.stroke(); u=ease_out(clamp(t/(d*.35)))-ease_in(clamp((t-d*.78)/(d*.2))); openhand(c,1290,1230-330*u,1.35,SKIN["dan"],-.08,sleeve=hexc("4F7CAC"))
@shot("e2",1)
def _(c,t,d): flat10(c,t,"grey",box=False); table(c,900); person(c,"dan",1230,1250,.86,mood="sad",look=(-.5,.3),t=t,allow_cut=True); c.save(); c.translate(700,930); c.scale(.9,.9); c.new_path(); c.move_to(-300,-40); c.line_to(300,-40); c.line_to(210,-440); c.line_to(-380,-440); c.close_path(); fillstroke(c,hexc("2A3150"),10); glowc(c,-60,-240,420,WARM,.2); circle(c,-60,-240,30,hexc("C9D1E0"),INK,5); c.restore(); table(c,990); cnt(c,203)
@shot("e3")
def _(c,t,d): wall(c,hexc("C95B4B"),hexc("BE5042")); floor(c,hexc("7A4B3A")); c.new_path(); c.move_to(1560,190); c.line_to(1330,870); c.line_to(1790,870); c.close_path(); fillstroke(c,hexc("2F7A4C"),9); [circle(c,1560+70*math.sin(i*2.2)*(i/4),330+i*85,15,LUCK2 if (int(t*2)+i)%2 else CORAL,INK,4) for i in range(6)]; person(c,"momh",700,1040,.82,mood="smile",look=(.6,.2),t=t); laptopback(c,1050,900,.7) if False else None; rrect(c,900,760,360,20,6); fillstroke(c,WOOD,8); line(c,930,780,930,1000,INK,14); line(c,1230,780,1230,1000,INK,14); c.save(); c.translate(1090,760); c.new_path(); c.move_to(-120,0); c.line_to(120,0); c.line_to(150,-170); c.line_to(-90,-170); c.close_path(); fillstroke(c,hexc("2A3150"),9); c.restore()
@shot("e3",1)
def _(c,t,d): grad(c,hexc("C95B4B"),hexc("8E3B34"),0,H); rrect(c,300,60,1320,860,14); fillstroke(c,hexc("55668F"),20); c.save(); rrect(c,310,70,1300,840,8); c.clip(); c.translate(310,70); c.scale(.677,.778); flat10(c,t,"grey",box=False); sofa(c,1040,760); c.restore(); u=ease_out(clamp(t/(d*.4))); openhand(c,820,1230-330*u,1.35,SKIN["momh"],.08,sleeve=hexc("E07A5F"))
@shot("e4")
def _(c,t,d): barbershop(c,t); person(c,"dan",960,1030,.80,mood="smile",look=(-.3,-.05),t=t); chap(t,d,4,"",CORAL) if False else None; cnt(c,260)
@shot("e4",1)
def _(c,t,d): grad(c,hexc("FFF6E5"),hexc("F3E3C2"),0,H); T(c,"HAIRCUTS",960,170,120,NAV,face="Bebas Neue",bold=False); [ (rrect(c,250+(i%10)*145,240+(i//10)*200,125,170,12),fillstroke(c,WHITE,6),T(c,str(i+1),312+(i%10)*145,345+(i//10)*200,64,hexc("9AA3B5")),(i in(2,11,20,27) and t>.2+.35*(2,11,20,27).index(i)) and (circle(c,312+(i%10)*145,325+(i//10)*200,70,mix(CORAL,WHITE,.35),INK,7),T(c,"✂" if False else str(i+1),312+(i%10)*145,348+(i//10)*200,66,WHITE))) for i in range(30)]
@shot("e5")
def _(c,t,d): barbershop(c,t); seated(c,"dan",1120,760,.68,mood="smile",look=(-.5,-.1),t=t) if False else person(c,"dan",1180,1030,.78,mood="smile",look=(-.5,0),t=t); person(c,"barber",760,1030,.82,mood="smile",look=(.5,-.12),t=t,talk=t<d*.85); cnt(c,260)
@shot("e6")
def _(c,t,d): grad(c,hexc("4A9A8E"),hexc("2F6E62"),0,H); face(c,"dan",t,"flat",(-.35,.25),talk=t<d*.7); cnt(c,260)
@shot("e7")
def _(c,t,d): grad(c,hexc("BFE9F2"),hexc("7FB4C9"),0,H); line(c,1500,0,1500,300,INK,34); c.new_path(); c.arc(1390,300,110,-math.pi*.5,0); c.save(); c.restore(); c.new_path(); c.move_to(1500,240); c.curve_to(1500,130,1250,130,1250,300); outline(c,60); c.stroke(); c.new_path(); c.move_to(1500,240); c.curve_to(1500,130,1250,130,1250,300); rgba(c,hexc("C9D1E0")); c.set_line_width(40); c.stroke(); [K.line(c,[(1236+i*14+4*math.sin(t*9+q+i),300+q*40) for q in range(9)],10,WHITE,.8) for i in range(3)]; openhand(c,1000,760,1.6,SKIN["barber"],.95,sleeve=hexc("2F6E62"))
@shot("e7",1)
def _(c,t,d): basin(c,t,ease_out(clamp(t/.7)),"flat" if t<1 else "sleep")
@shot("e8")
def _(c,t,d): basin(c,t,1.,"sad" if t<d*.6 else "flat"); cnt(c,260)
@shot("e8",1)
def _(c,t,d): grad(c,hexc("2F6E62"),hexc("16302C"),0,H); n=260+(1 if t>d*.45 else 0); cnt(c,n,x=960-368*2.4/2,y=420,s=2.4)
@shot("e9")
def _(c,t,d): grad(c,hexc("8A5A3A"),hexc("5E3B26"),0,H); [line(c,0,120+i*170,W,120+i*170,hexc("4A2E1E"),6) for i in range(6)]; receipt(c,620,560,360,560,[("WASH","8.00"),("TOTAL","8.00")],-.05,True); [ (c.save(),c.translate(1240+i*40,520+i*46),c.rotate(-.12+.09*i),rrect(c,-190,-90,380,180,12),fillstroke(c,hexc("8FCB9B"),8),circle(c,0,0,50,hexc("DDF3E0"),INK,6),T(c,"5",0,22,66,hexc("2F7A4C")),c.restore()) for i in range(int(clamp(t/(d*.6))*3.99))]
# ------------------------------------------------------------------------------------------------ f
@shot("f0")
def _(c,t,d): flat10(c,t,"dawn",box=False); person(c,"dan",960,1010,.80,pose="call",mood="smile",look=(.3,0),t=t); chap(t,d,5,"GOOD, BUSY",LUCK2); cnt(c,305)
def split(c,t,ta=0,ma="smile",mb="smile"):
    c.save(); c.rectangle(0,0,955,H); c.clip(); c.translate(-480,0); flat10(c,t,"dawn",box=False); person(c,"dan",960,1030,.84,pose="call",mood=ma,look=(.4,0),t=t,talk=ta==1); c.restore()
    c.save(); c.rectangle(965,0,955,H); c.clip(); c.translate(480,0); wall(c,hexc("8E5A5A"),hexc("965F5F")); floor(c,hexc("6B4A3A")); window(c,t,1180,180,300,300,sky="dawn"); person(c,"sam",960,1030,.84,pose="call",mood=mb,look=(-.4,0),t=t,talk=ta==2); c.restore(); line(c,960,0,960,H,INK,16)
@shot("f1")
def _(c,t,d): split(c,t,2 if t<d*.8 else 0,"flat","grin")
@shot("f2")
def _(c,t,d): grad(c,hexc("F7A65A"),hexc("FFE3A8"),0,H); person(c,"dan",960,1480,1.18,pose="call",mood="grin",look=(.3,0),t=t,talk=t<d*.8); cnt(c,305)
@shot("f3")
def _(c,t,d): grad(c,hexc("8E5A5A"),hexc("C98A7A"),0,H); person(c,"sam",960,1480,1.18,pose="call",mood="grin",look=(-.3,0),t=t,talk=t<d*.8)
@shot("f4")
def _(c,t,d): split(c,t,0,"flat","flat"); 
@shot("f4",1)
def _(c,t,d): c.save(); c.rectangle(0,0,955,H); c.clip(); c.translate(-480,0); flat10(c,t,"night",cold=True,box=False); sofa(c,960,740,520); seated(c,"dan",960,740,.60,mood="sad",look=(.1,.4),t=t); c.restore(); c.save(); c.rectangle(965,0,955,H); c.clip(); c.translate(480,0); wall(c,hexc("4E3A4A"),hexc("553F50")); floor(c,hexc("4A3A3A")); window(c,t,1180,180,300,300,sky="night"); sofa(c,960,740,520,hexc("8E5A5A")); seated(c,"sam",960,740,.60,mood="sad",look=(-.1,.4),t=t); c.restore(); line(c,960,0,960,H,INK,16)
@shot("f5")
def _(c,t,d): grad(c,hexc("22305E"),hexc("141B3A"),0,H); [ (rrect(c,90+i*225,170+(j%2)*0+j*300,190,230,10),fillstroke(c,hexc("FFE1A0") if (i+j*3)%4 else hexc("2F6E86"),7)) for i in range(8) for j in range(3)]; cnt(c,305,x=1480,y=40)
@shot("f5",1)
def _(c,t,d): grad(c,hexc("FFF6E5"),hexc("F3E3C2"),0,H); T(c,"WHEN WAS YOUR LAST HUG?",960,220,130,NAV,face="Bebas Neue",bold=False); [ (rrect(c,430,320+i*170,1060,130,30),fillstroke(c,WHITE if not(i==3 and t>d*.5) else CORAL,8),T(c,s,960,408+i*170,70,NAV if not(i==3 and t>d*.5) else WHITE)) for i,s in enumerate(("today","this month","this year","longer than a year"))]
@shot("f5",2)
def _(c,t,d):
    grad(c,hexc("2C3A66"),hexc("1A2346"),0,H); k=clamp((t-.5)/.6); [person(c,q,380+i*385,1010,.70,mood="smile" if i<3 else "sad",look=(.05,0),t=t+i) for i,q in enumerate(("coll","guest2","coll2","dan"))]; c.save(); c.rectangle(1350,0,570,H); c.clip(); glowc(c,1535,600,520*k+1,CORAL,.35); c.restore(); person(c,"dan",1535,1010,.70,mood="sad",look=(0,.2),t=t); T(c,"1 IN 4",1535,130,120,CORAL,face="Bebas Neue",bold=False) if k>0 else None
@shot("f6")
def _(c,t,d): bus(c,t,[("coll3","E0607E"),("guest2","6B8F5A"),("coll","2F8F83"),("dan","4F7CAC")])
@shot("f6",1)
def _(c,t,d): grad(c,hexc("C8553D"),hexc("8E3B2C"),0,H); rrect(c,160,140,1600,620,70); fillstroke(c,hexc("D9694E"),12); rrect(c,100,740,1720,260,60); fillstroke(c,hexc("E07A5F"),12); c.save(); c.translate(960,745+4*math.sin(t*9)); rrect(c,-230,-430,460,430,70); fillstroke(c,hexc("4F7CAC"),12); rrect(c,-160,-230,320,190,30); fillstroke(c,hexc("3B5F86"),9); c.new_path(); c.arc(0,-430,90,math.pi,TAU); outline(c,26); c.stroke(); c.restore(); T(c,"TAKEN",960,320 if False else 960,130,WHITE,face="Bebas Neue",bold=False)
@shot("f7")
def _(c,t,d): street(c,t,"grey" if False else "day"); [person(c,k,300+i*330,1010,.66,mood="smile",look=(.5 if i%2==0 else -.5,0),t=t+i) for i,k in enumerate(("coll3","guest2","dan","coll","coll2"))]; [ (T(c,"after you",300+i*330,150+0,0) if False else None) for i in range(1)]
@shot("f7",1)
def _(c,t,d): wall(c,hexc("8894B8"),hexc("929EC2")); floor(c,hexc("6B6E88")); frontdoor(c,t,op=1,code=False); person(c,"coll2",640,1010,.70,mood="smile",look=(.5,0),t=t); person(c,"coll3",1290,1010,.72,mood="smile",look=(-.5,0),t=t); k=int(t*1.6)%2; x=640 if k else 1290; rrect(c,x-190,40,380,100,40); fillstroke(c,WHITE,7); T(c,"after you",x,108,56,NAV)
@shot("f8")
def _(c,t,d): wall(c,hexc("6F7FA8"),hexc("7888B0")); floor(c,hexc("5C5F78")); frontdoor(c,t,x=640,op=1,code=False); person(c,"coll",720,1010,.80,mood="grin",look=(.6,0),t=t); person(c,"dan",1290,1010,.80,mood="oh",look=(-.6,0),t=t); cnt(c,400)
def openarms(c,key,x,y,s,t,k=1.,mood="grin",look=(0,0)):
    person(c,key,x,y,s,mood=mood,look=look,t=t,arms=(False,False)); PP=P.CAST[key]; top=-PP["h"]+285; sh=150 if not PP.get("female") else 126; c.save(); c.translate(x,y); c.scale(s,s); col=hx(PP.get("coat") or PP["shirt"]); [P.arm(c,q*(sh-14),top+34,q*(sh+60+190*k),top+150-170*k,col,46,q,SKIN[key],elbow_out=.35) for q in(-1,1)]; c.restore()
@shot("f8",1)
def _(c,t,d): grad(c,hexc("FFE3A8"),hexc("F0A46B"),0,H); openarms(c,"coll",960,1420,1.08,t,ease_out(clamp(t/.5)),look=(0,.02)); cnt(c,400)
@shot("f9")
def _(c,t,d): grad(c,hexc("6F7FA8"),hexc("4A5A86"),0,H); person(c,"dan",960,1440,1.12,mood="worried",look=(-.2,.1),t=t); cnt(c,400)
@shot("f9",1)
def _(c,t,d): grad(c,hexc("6F7FA8"),hexc("4A5A86"),0,H); u=ease_out(clamp(t/(d*.4))); y=3*math.sin(t*14); strokehand(c,1010+260*(1-u),560+y,1.7,SKIN["dan"],hexc("4F7CAC"),0); c.save(); c.translate(905-260*(1-u),580+y); c.scale(-1,1); strokehand(c,0,0,1.6,SKIN["coll"],hexc("2F8F83"),0); c.restore(); T(c,"“NICE TO MEET YOU.”",960,980,100,WHITE,face="Bebas Neue",bold=False)
# ------------------------------------------------------------------------------------------------ g
@shot("g0")
def _(c,t,d): grad(c,hexc("0B1330"),hexc("26315C"),0,820); stars(c,t,60,3,500); c.rectangle(0,820,W,260); rgba(c,hexc("1A2140")); c.fill(); line(c,0,820,W,820,INK,8); X=2100-1500*ease_out(clamp(t/d)); [ (rrect(c,X-900+i*640,560,620,240,34),fillstroke(c,hexc("3A86A2"),9),[ (rrect(c,X-860+i*640+k*145,600,115,100,12),fillstroke(c,hexc("FFE9B8"),6)) for k in range(4)]) for i in range(3)]; glowc(c,X-920,700,360,hexc("FFF3C4"),.5); chap(t,d,6,"DAY 411",CORAL)
@shot("g1")
def _(c,t,d): train(c,t,stop=-3000,ad=False); seated(c,"danj",1240,745,.66,mood="flat",look=(.3,.2),t=t); u=ease_out(clamp(t/(d*.6))); x=330+200*u; person(c,"ruth",x,1010,.74,mood="flat",look=(.4,.1),t=t); oranges(c,x+165,930,.72); cnt(c,411)
@shot("g1",1)
def _(c,t,d): grad(c,hexc("9C6BB8"),hexc("7E529A"),0,H); line(c,960,0,960,H,hexc("5E3B78"),12); [ (circle(c,1030+(70 if i==2 else 0),180+i*210,48,hexc("F3E3C2"),INK,9),[circle(c,1030+(70 if i==2 else 0)+a*14,180+i*210+b*14,6,INK) for a in(-1,1) for b in(-1,1)]) for i in range(5)]; [line(c,860,180+i*210+(0 if i!=2 else 0),920,180+i*210,hexc("5E3B78"),12) for i in range(5)]; line(c,1100,600,1240,560,hexc("5E3B78"),9); T(c,"",0,0)
@shot("g1",2)
def _(c,t,d): grad(c,hexc("5C6478"),hexc("3B4258"),0,H); oranges(c,960+4*math.sin(t*8),760,3.2)
@shot("g2")
def _(c,t,d): train(c,t,ad=False); seated(c,"danj",1100,745,.66,mood="oh",look=(-.5,-.3),t=t); person(c,"ruth",560,1010,.74,mood="smile",look=(.5,.05),t=t,talk=t<d*.8); oranges(c,725,930,.72); 
@shot("g3")
def _(c,t,d): train(c,t,ad=False); u=ease_in_out(clamp(t/(d*.7))); seated(c,"danj",1005,745,.66,mood="smile",look=(-.5,.3),t=t); c.save(); c.translate(790+470*u,745-150*math.sin(u*math.pi)); rrect(c,-70,-170,140,170,24); fillstroke(c,hexc("4F7CAC"),8); c.new_path(); c.arc(0,-170,36,math.pi,TAU); outline(c,10); c.stroke(); c.restore(); cnt(c,411)
@shot("g4")
def _(c,t,d): train(c,t); k=ease_in(clamp((t-.7)/(d*.45))); ruthlean(c,t,k,dm="flat",dl=(.3,.1)); cnt(c,411)
@shot("g4",1)
def _(c,t,d): grad(c,hexc("2A3558"),hexc("4A5F88"),0,H); ruthlean(c,t,1,x=740,y=1150,s=1.16,dm="oh",dl=(-.6,.1),bag=False)
@shot("g5")
def _(c,t,d): train(c,t); person(c,"coll3",420,1010,.0001) if False else None; ruthlean(c,t,1,dm="worried",dl=(.5 if int(t*1.4)%2 else -.5,0)); cnt(c,411)
@shot("g5",1)
def _(c,t,d): bus(c,t,[("coll2","E0607E"),("coll","6B8F5A"),("guest1","2F8F83"),("guest2","4F7CAC")],("22305E","55668F"))
@shot("g6")
def _(c,t,d): grad(c,hexc("39465F"),hexc("2A3346"),0,H); k=clamp(t/d); [glowc(c,640,430,q*k+1,WARM,.35) for q in(420,760,1100)]; c.save(); c.translate(700,430+4*math.sin(t*1.6)); c.scale(1.9,1.9); c.rotate(.45); P.head(c,P.CAST["ruth"],mood="sleep",look=(0,0),t=t); c.restore(); c.new_path(); c.move_to(860,620); c.curve_to(1050,560,1500,600,1920,820); c.line_to(1920,1080); c.line_to(700,1080); c.close_path(); fillstroke(c,hexc("39465F"),12); [K.line(c,[(960+i*200,700+i*36),(1040+i*200,1080)],8,hexc("2A3346")) for i in range(4)]; [glowc(c,900,760,q*k+1,WARM,.28) for q in(300,620)]
@shot("g6",1)
def _(c,t,d):
    grad(c,hexc("0E1430"),hexc("26315C"),0,860); stars(c,t,40,6,380); c.rectangle(0,860,W,220); rgba(c,hexc("1A2140")); c.fill(); rrect(c,560,330,800,540,6); fillstroke(c,hexc("6B7690"),10); c.new_path(); c.move_to(500,345); c.line_to(960,90); c.line_to(1420,345); c.close_path(); fillstroke(c,hexc("4A4F6E"),10)
    for i,(x,y) in enumerate(((640,420),(890,420),(1140,420),(640,640),(1140,640))): on=t>d*(.08+.16*i); rrect(c,x,y,140,150,8); fillstroke(c,hexc("FFE1A0") if on else hexc("232B4A"),8); on and glowc(c,x+70,y+75,230,AMB2,.4)
    rrect(c,890,640,140,230,6); fillstroke(c,hexc("8E6B5A"),8); line(c,0,860,W,860,INK,8)
@shot("g7")
def _(c,t,d): grad(c,hexc("4A5F88"),hexc("2A3558"),0,H); face(c,"danj",t,"sad",(.05,-.55),tear=2 if t>.6 else 0); cnt(c,411)
@shot("g7",1)
def _(c,t,d): wall(c,hexc("8FA3B8"),None,H,False); rrect(c,240,170,1440,620,20); fillstroke(c,WHITE,14); w=.0 if t<1 else 6*math.sin(t*3); T(c,"CAR INSURANCE.",960,400+w*.3,180,hexc("2F5FA8"),face="Bebas Neue",bold=False); T(c,"FEEL COVERED.",960,620-w*.3,180,hexc("2F5FA8"),face="Bebas Neue",bold=False); rrect(c,1240,700,360,60,20); fillstroke(c,CORAL,7); T(c,"CALL NOW",1420,746,44,WHITE,face="Bebas Neue",bold=False); u=clamp(t/d); [ellipse(c,300+i*330,900+((t*60+i*77)%140),20,26,hexc("9FD8FF"),None) for i in range(0)]
@shot("g8")
def _(c,t,d): 
    wall(c,hexc("8FA3B8"),None,930,False); floor(c,hexc("5C6478"),930); u=ease_in_out(clamp(t/(d*.22)))-ease_in_out(clamp((t-d*.72)/(d*.2))); rrect(c,560,100,800,832,20); fillstroke(c,hexc("55657D"),12); c.save(); c.rectangle(590,130,740,802); c.clip(); grad(c,hexc("2B3A5E"),hexc("4A5A7E"),130,930); rrect(c,700,230,520,120,10); fillstroke(c,hexc("1F6F78"),8); T(c,"YOUR STOP",960,322,90,WHITE,face="Bebas Neue",bold=False); lamp(c,1180,932,420); c.rectangle(590,860,740,80); rgba(c,hexc("6E7A92")); c.fill(); [ (rrect(c,590+q*370+(-340*u if q==0 else 340*u),130,370,802,0),fillstroke(c,hexc("C9D1E0"),9),rrect(c,650+q*370+(-340*u if q==0 else 340*u),220,250,380,30),fillstroke(c,hexc("2B3A5E"),7)) for q in(0,1)]; c.restore(); cnt(c,411)
@shot("g8",1)
def _(c,t,d): train(c,t,stop=0 if t<d*.5 else -(t-d*.5)*900,ad=False); ruthlean(c,t,1,dm="flat",dl=(.3,-.45)); cnt(c,411)
@shot("g9")
def _(c,t,d):
    grad(c,hexc("FFF6E5"),hexc("F3E3C2"),0,H); line(c,160,560,1760,560,hexc("1F6F78"),30); names=("YOURS","MILL LANE","NORTH","PARK","END"); u=run(0,4,t,d,.05,.9)
    for i,s in enumerate(names): x=200+i*380; circle(c,x,560,40,WHITE if i>u else LUCK2,INK,10); T(c,s,x,460,66 if i else 80,CORAL if i==0 else NAV,face="Bebas Neue",bold=False)
    x=200+u*380; rrect(c,x-90,620,180,90,26); fillstroke(c,hexc("3A86A2"),9); [ (rrect(c,x-66+k*46,640,36,34,6),fillstroke(c,hexc("FFE9B8"),4)) for k in range(3)]
@shot("g10")
def _(c,t,d): k=clamp((t-.5)/.15); train(c,t,speed=0,lit=.5+.9*k,stop=-3000,ad=False); ruthlean(c,0,1-.6*k,dm="flat",dl=(-.4,.1),mood="sleep" if k<1 else "oh"); k>=1 and glowc(c,960,300,1100,WHITE,.18)
@shot("g11")
def _(c,t,d): train(c,0,speed=0,lit=1.4,stop=-3000,ad=False); seated(c,"danj",1100,745,.66,mood="smile",look=(-.5,0),t=t); seated(c,"ruth",760,745,.66,mood="oh",look=(.5,-.05),t=t,talk=t<d*.85); oranges(c,750,765,.72)
@shot("g12")
def _(c,t,d): grad(c,hexc("8FA3B8"),hexc("5C6F8E"),0,H); face(c,"danj",t,"smile",(-.35,.1),talk=t<d*.75)
@shot("g13")
def _(c,t,d): grad(c,hexc("C9B4DC"),hexc("9C6BB8"),0,H); face(c,"ruth",t,"smile",(.35,-.05),talk=t<d*.8)
@shot("g14")
def _(c,t,d): grad(c,hexc("8FA3B8"),hexc("5C6F8E"),0,H); face(c,"danj",t,"oh" if t<1.2 else "sad",(-.25,.3),tear=1 if t>1.4 else 0)
@shot("g14",1)
def _(c,t,d): grad(c,hexc("C9B4DC"),hexc("9C6BB8"),0,H); face(c,"ruth",t,"flat" if t<d*.5 else "smile",(.25,.05),y=1720,s=1.45)
@shot("g15")
def _(c,t,d): train(c,0,speed=0,lit=1.2,stop=-3000,ad=False); seated(c,"danj",1080,745,.66,mood="flat",look=(-.6,.05),t=t); seated(c,"ruth",780,745,.66,mood="sad",look=(.35,.35),t=t,talk=t<d*.5); oranges(c,770,765,.72)
@shot("g15",1)
def _(c,t,d): grad(c,hexc("C9B4DC"),hexc("7E529A"),0,H); glowc(c,960,520,700,WARM,.3); face(c,"ruth",t,"smile",(.3,.05),talk=t<d*.8,tear=1)
@shot("g16")
def _(c,t,d): grad(c,hexc("141B3A"),hexc("2A2250"),0,H); cnt(c,411,x=220,y=420,s=1.9); k=ease_out(clamp((t-.7)/.5)); k>0 and cnt(c,1461,x=1010+300*(1-k),y=420,s=1.9)
# ------------------------------------------------------------------------------------------------ h
@shot("h0")
def _(c,t,d): busstop(c,t); seated(c,"ruth",780,745,.66,mood="smile",look=(.4,.1),t=t); seated(c,"danj",1100,745,.66,mood="smile",look=(-.4,.1),t=t); oranges(c,540,745,.66,4); chap(t,d,7,"GO FIRST",LUCK2)
@shot("h0",1)
def _(c,t,d): grad(c,hexc("33406E"),hexc("1A2346"),0,H); glowc(c,960,500,760,AMB2,.35); openhand(c,640,980,1.35,SKIN["ruth"],.55,sleeve=hexc("9C6BB8")); openhand(c,1300,980,1.35,SKIN["danj"],-.55,sleeve=hexc("39465F")); u=ease_in_out(clamp((t-.4)/(d*.4))); ox=790+380*u; oy=760-120*math.sin(u*math.pi); circle(c,ox,oy,84,hexc("FF9F2E"),INK,10); circle(c,ox,oy,64,hexc("FFC56B")); [line(c,ox,oy,ox+60*math.cos(i*TAU/8),oy+60*math.sin(i*TAU/8),hexc("FF9F2E"),6) for i in range(8)]
@shot("h1")
def _(c,t,d): gate(c,t); u=ease_out(clamp(t/(d*.8))); person(c,"ruth",620+250*u,1010,.70,mood="smile",look=(.4,0),t=t); person(c,"danj",400+190*u,1010,.72,mood="smile",look=(.4,.05),t=t); 
@shot("h1",1)
def _(c,t,d): grad(c,hexc("33406E"),hexc("141B3A"),0,H); glowc(c,1500,300,800,AMB2,.35); face(c,"danj",t,"worried",(.3 if t>d*.5 else -.1,.35 if t<d*.5 else .05))
@shot("h2")
def _(c,t,d): gate(c,t); person(c,"ruth",1080,1010,.74,mood="flat",look=(-.5,-.05),t=t); person(c,"danj",680,1010,.76,mood="worried",look=(.5,.1),t=t,talk=t<d*.85)
@shot("h3")
def _(c,t,d): grad(c,hexc("33406E"),hexc("5B4A7E"),0,H); glowc(c,960,420,800,AMB2,.45); openarms(c,"ruth",960,1400,1.10,t,ease_out(clamp((t-d*.45)/.6)),"smile"); 
@shot("h4")
def _(c,t,d): gate(c,t,x=1500); backhug(c,"ruth","danj",820,1010,.78,t,"sleep","sleep"); glowc(c,820,560,640,WARM,.28)
@shot("h4",1)
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("7E529A"),0,H); glowc(c,960,520,900,WHITE,.25); backhug(c,"ruth","danj",960,1470,1.18,t,"sleep","sleep"); hugtear(c,"ruth",960,1470,1.18,t)
@shot("h5")
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("A9566B"),0,H); glowc(c,960,520,900,WHITE,.35); n=int(round(411*(1-ease_in_out(clamp((t-.3)/(d*.5)))))); w=(140+30+66*len(str(n))); cnt(c,n,x=960-w*2.6/2,y=400,s=2.6)
@shot("h6")
def _(c,t,d): airport(c,t); X=run(560,1240,t,d,0,1); person(c,"dan",X,1000,.76,mood="grin",look=(.4,0),t=t); suitcase(c,X-190,1010,.70)
@shot("h6",1)
def _(c,t,d): street(c,t,"dusk" if False else "day"); house_front(c,960,880,900,560,hexc("F2C9A0")); rrect(c,880,620,160,250,8); fillstroke(c,CORAL,8); circle(c,1015,750,10,LUCK2,INK,4); person(c,"dan",820,1000,.50,mood="smile",look=(.4,-.1),t=t,pose="hand_up_small"); [line(c,1070+i*30,560-i*22,1100+i*38,530-i*26,INK,10) for i in range(3) if int(t*5)%4!=3]
@shot("h7")
def _(c,t,d): wall(c,hexc("F0C79A"),hexc("ECBE8C")); floor(c,hexc("A9744A")); frontdoor(c,t,x=640,op=1,code=False,col=CORAL); person(c,"dan",640,960,.70,mood="flat",look=(.5,0),t=t); person(c,"momh",1180,1010,.80,mood="worried",look=(-.6,-.05),t=t,talk=t<d*.85)
@shot("h8")
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("E0906B"),0,H); face(c,"dan",t,"smile",(.35,.05),talk=t<d*.7,tear=1 if t>d*.4 else 0)
@shot("h9")
def _(c,t,d): wall(c,hexc("F0C79A"),hexc("ECBE8C")); floor(c,hexc("A9744A")); window(c,t,1360,180,340,300,sky="dawn"); glowc(c,960,560,760,WARM,.35); backhug(c,"momh","dan",960,1010,.80,t,"smile","sleep")
@shot("h9",1)
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("C9705A"),0,H); rrect(c,560,170,800,1100,200); fillstroke(c,hexc("4F7CAC"),14); [K.line(c,[(760+i*200,300),(740+i*210,1080)],8,hexc("3B5F86")) for i in range(3)]; u=.5+.5*math.sin(t*1.2); strokehand(c,960,520+60*u,1.55,SKIN["momh"],hexc("E07A5F"),-.5)
@shot("h10")
def _(c,t,d): street(c,t,"day"); u=ease_in(clamp(t/(d*.35))); 
@shot("h11")
def _(c,t,d): grad(c,hexc("FFD27A"),hexc("F0A46B"),0,H); backhug(c,"sam","dan",960,1430,1.14,t,"talk" if t<d*.75 else "grin","sleep")
@shot("h12")
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("C9705A"),0,H); glowc(c,960,480,900,WHITE,.25); k=clamp((t-.6)/.5); backhug(c,"sam","dan",960,1470,1.20,t,"grin" if k<.5 else "sad","sleep"); k>=.9 and hugtear(c,"sam",960,1470,1.20,t)
@shot("h13")
def _(c,t,d): bus(c,t,[("coll2","E0607E"),("coll3","6B8F5A"),("coll","2F8F83"),("guest2","8E6BBF")]); [cnt(c,n,x=60+i*490,y=20,s=.8) for i,n in enumerate((88,512,233,1290))]
@shot("h13",1)
def _(c,t,d): grad(c,hexc("FFF6E5"),hexc("F3E3C2"),0,H); [person(c,k,560+i*800,1420,1.02,mood="grin",look=(.5-i,0),t=t+i,talk=(int(t*1.1)%2)==i) for i,k in enumerate(("coll2","coll"))]; [ (rrect(c,x-190,30,380,110,44),fillstroke(c,WHITE,7),T(c,s,x,104,64,NAV)) for x,s in((560,"good!"),(1360,"busy!"))] if False else None
@shot("h14")
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("A9566B"),0,H); glowc(c,960,540,800,WHITE,.3); forearm(c,-80,760,900,640,SKIN["dan"],170,hexc("4F7CAC")); u=ease_out(clamp(t/(d*.6))); strokehand(c,860+300*(1-u),610,1.5,SKIN["ruth"],hexc("9C6BB8"),-.18); openhand(c,900,640,1.0,SKIN["dan"],1.45) if False else None
@shot("h15")
def _(c,t,d): grad(c,hexc("F6C28B"),hexc("C9705A"),0,H); glowc(c,960,520,900,WHITE,.35); openarms(c,"dan",960,1440,1.12,t,ease_out(clamp((t-.2)/.7)),"smile",(0,.02))
@shot("end")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14213D"),0,H); T(c,"WATCH THIS ONE NEXT",960,190,110,WHITE,face="Bebas Neue",bold=False); rrect(c,560,560,800,450,20); fillstroke(c,hexc("1B2338"),8); T(c,"SUBSCRIBE",300,850,64,LUCK2); circle(c,300,640,130,hexc("1B2338"),INK,8); b=10*math.sin(t*4); K.line(c,[(960,260+b),(960,470+b)],26,LUCK2); K.line(c,[(890,400+b),(960,480+b),(1030,400+b)],26,LUCK2)
@shot("h10")
def _(c,t,d): street(c,t,"day"); u=ease_in(clamp(t/(d*.3))); (person(c,"sam",1240,1010,.76,mood="oh",look=(-.5,0),t=t),openarms(c,"dan",520+430*u,1010,.76,t,1,"grin",(.5,0))) if u<1 else backhug(c,"sam","dan",1090,1010,.78,t,"oh","sleep",2)

# ------------------------------------------------------------------------------------------------ replici adăugate
@shot("c7b")
def _(c,t,d):
    grad(c,hexc("33406E"),hexc("1A2346"),0,H); glowc(c,960,560,700,AMB2,.3); X=960
    for i,(k,x) in enumerate((("coins",330),("bump",960),("palm",1590))):
        u=1-ease_in_out(clamp((t-.9-i*.55)/.9))*.72; rrect(c,x-250,190,500,560,30); fillstroke(c,hexc("FFE1A0") if u>.9 else hexc("4A5684"),11)
        c.save(); rrect(c,x-238,202,476,536,24); c.clip()
        if i==0: strokehand(c,x-60,380,.72,SKIN["coll2"],hexc("8E6BBF"),2.95); openhand(c,x+20,690,.80,SKIN["dan"],-.2,sleeve=hexc("4F7CAC")); [circle(c,x+30+q*36,486-q*8,20,LUCK2,INK,5) for q in range(3)]
        elif i==1: person(c,"coll2",x+92,1010,.66,mood="oh",look=(-.4,0),t=t); person(c,"dan",x-92,1010,.66,mood="oh",look=(.4,0),t=t)
        else: forearm(c,x-300,600,x+190,600,hexc("4F7CAC"),150); strokehand(c,x-40,530,.95,SKIN["coll3"],hexc("E0607E"),-.9)
        c.set_source_rgba(.10,.13,.28,(1-u)); c.paint(); c.restore()
    cnt(c,31)
@shot("c7b",1)
def _(c,t,d): flat10(c,t); person(c,"dan",960,1010,.80,mood="flat",look=(0,.6),t=t); cnt(c,31)
@shot("d8b")
def _(c,t,d): street(c,t,"day"); person(c,"dan",1090,1010,.78,mood="flat",look=(.5,0),t=t); u=ease_out(clamp((t-.2)/.9)); bigdog(c,860+80*u,1016,.72,t,u,False); cnt(c,170)
@shot("d8b",1)
def _(c,t,d): grad(c,hexc("8FD3FF"),hexc("E8F7FF"),0,H); c.rectangle(0,930,W,150); rgba(c,hexc("B9A58C")); c.fill(); person(c,"dan",1210,1230,1.02,mood="oh" if t<d*.4 else "smile",look=(-.5,.7),t=t); bigdog(c,1010,1090,1.12,t,1,True); cnt(c,170)
@shot("d8c")
def _(c,t,d): grad(c,hexc("8E7BC2"),hexc("F2A66B"),0,H); c.rectangle(0,900,W,180); rgba(c,hexc("6E5A78")); c.fill(); X=-900+ease_in(clamp(t/d))*3200; rrect(c,X,430,1150,430,50); fillstroke(c,hexc("C8553D"),12); [ (rrect(c,X+50+i*215,490,180,170,16),fillstroke(c,hexc("FFF0B8"),9)) for i in range(5)]; [circle(c,X+q,870,62,hexc("2B2F42"),INK,11) for q in(220,920)]; person(c,"dan",1090,1040,.80,mood="smile",look=(-.4,.7),t=t); bigdog(c,942,1046,.76,t,1,True); cnt(c,170)
@shot("f7b")
def _(c,t,d):
    grad(c,hexc("DCE4F2"),hexc("BFCBE3"),0,H); rrect(c,210,120,1500,800,40); fillstroke(c,WHITE,12); rrect(c,210,120,1500,130,40); fillstroke(c,hexc("2F8F83"),12); T(c,"TEAM CHAT",960,212,80,WHITE,face="Bebas Neue",bold=False)
    rrect(c,280,330,760,130,46); fillstroke(c,hexc("E4EAF5"),8); T(c,"How was your weekend?",660,415,60,NAV)
    a="I haven't been hugged in"; n=int(len(a)*clamp(t/(d*.42))) if t<d*.55 else int(len(a)*(1-clamp((t-d*.55)/(d*.16)))); m=a[:n] if t<d*.74 else "Good! Busy."[:int(11*clamp((t-d*.74)/(d*.16)))]
    rrect(c,280,720,1360,140,46); fillstroke(c,hexc("F6F8FC"),9); T(c,(m+("|" if int(t*3)%2 else " ")) or " ",330,810,62,NAV,al="l")
@shot("f7b",1)
def _(c,t,d): grad(c,hexc("39466E"),hexc("222B4A"),0,H); face(c,"dan",t,"worried" if t<d*.5 else "smile",(0,.2 if t<d*.5 else 0),talk=False)
@shot("g15b")
def _(c,t,d): train(c,0,speed=0,lit=1.2,stop=-3000,ad=False); seated(c,"danj",1080,745,.66,mood="sad",look=(-.6,.05),t=t); seated(c,"ruth",780,745,.66,mood="smile",look=(-.6,-.3),t=t); oranges(c,770,765,.72)
@shot("h0b")
def _(c,t,d): grad(c,hexc("1A2346"),hexc("33406E"),0,H); glowc(c,960,470,760,AMB2,.3); face(c,"ruth",t,"smile",(.45,-.1),talk=True)
@shot("h0b",1)
def _(c,t,d):
    wall(c,hexc("3B4470"),hexc("434D7C")); floor(c,hexc("4E4058")); rrect(c,330,250,1260,560,60); fillstroke(c,hexc("8A5A3C"),13); rrect(c,390,560,1140,470,60); fillstroke(c,hexc("9C6BB8"),13); [K.line(c,[(450+i*170,600),(440+i*172,1010)],8,hexc("85569F")) for i in range(7)]
    for q,sg in((900,-1),(1080,1)):
        c.save(); c.translate(q,560); c.rotate(sg*(.10+.05*math.sin(t*3+q))); sk=hexc("E8B89A"); rrect(c,-58,-170,116,230,54); fillstroke(c,sk,12); [ellipse(c,(-46+i*23)*sg*-1,-176+abs(i-0)*7,(21,14,13,12,11)[i],(26,19,18,17,15)[i],sk,INK,8) for i in range(5)]; c.restore()
    rrect(c,390,560,1140,120,50); fillstroke(c,hexc("F3E3C2"),13); T(c,"Z z z",1330,210-20*math.sin(t*2),110,WHITE)
@shot("h0c")
def _(c,t,d): busstop(c,t); seated(c,"ruth",780,745,.66,mood="sad",look=(-.3,.5),t=t); seated(c,"danj",1100,745,.66,mood="sad",look=(-.5,.1),t=t); [circle(c,1250+q*34,760-(q%2)*8,12,hexc("FF9F2E"),INK,5) for q in range(3)]
@shot("h8b")
def _(c,t,d):
    grad(c,hexc("E9EEF4"),hexc("C7D2DF"),0,H)
    for x in(300,1360): rrect(c,x,170,300,420,140); fillstroke(c,hexc("8FD3FF"),16); c.save(); rrect(c,x+8,178,284,404,132); c.clip(); [ellipse(c,x-80+((t*70+i*190+x)%460),320+i*100,90,32,WHITE,None) for i in range(3)]; c.restore()
    rrect(c,620,330,680,900,120); fillstroke(c,hexc("3B5F86"),14); rrect(c,700,250,520,260,90); fillstroke(c,hexc("4F78A6"),12); person(c,"dan",960,1560,1.10,mood="worried",look=(.1,.3),t=t,talk=True)
@shot("h8b",1)
def _(c,t,d): wall(c,hexc("F0C79A"),hexc("ECBE8C")); floor(c,hexc("A9744A")); frontdoor(c,t,x=640,op=1,code=False,col=CORAL); person(c,"dan",640,960,.70,mood="cry",look=(.5,0),t=t); person(c,"momh",1180,1010,.80,mood="worried",look=(-.6,-.05),t=t)

@shot("a0",1)
def _(c,t,d): grad(c,hexc("1F6F78"),hexc("123F50"),0,H); [ (rrect(c,(i*760-t*900)%3040-600,120,300,420,40),rgba(c,hexc("FFE1A0"),.16),c.fill()) for i in range(4)]; person(c,"danj",960,1500+5*math.sin(t*9),1.25,mood="oh" if t<d*.35 else "flat",look=(-.75+.2*math.sin(t*2),.15),t=t)
@shot("a6",1)
def _(c,t,d):
    grad(c,hexc("2A3358"),hexc("131A38"),0,H); u=clamp(t/d); top=420+200*u; glowc(c,960,top-60,760,AMB2,.42-.16*u); c.rectangle(0,900,W,180); rgba(c,hexc("6A4A34")); c.fill(); line(c,0,900,W,900,INK,8)
    ellipse(c,960,902,250,40,hexc("C9D1E0"),INK,12); rrect(c,860,top,200,900-top,34); fillstroke(c,hexc("F6F1E4"),13); [ (rrect(c,872+q*60,top+8,30,70+q*34+70*u,15),rgba(c,hexc("DCD2BC")),c.fill()) for q in range(3)]
    line(c,960,top,960,top-38,INK,10); w=math.sin(t*7)*7; z=1.35-.5*u
    for r_,col in((1,hexc("FF9F2E")),(.55,hexc("FFF0B8"))): c.new_path(); y0=top-24; c.move_to(960,y0); c.curve_to(960-60*z*r_,y0-30*z*r_,960-30*z*r_,y0-90*z*r_,960+w,y0-150*z*r_); c.curve_to(960+30*z*r_,y0-90*z*r_,960+60*z*r_,y0-30*z*r_,960,y0); c.close_path(); fillstroke(c,col,10) if r_==1 else (rgba(c,col),c.fill())
@shot("g11",1)
def _(c,t,d): grad(c,hexc("8796AC"),hexc("66768F"),0,H); rrect(c,1060,130,760,560,60); fillstroke(c,hexc("0E1430"),16); c.save(); rrect(c,1072,142,736,536,50); c.clip(); line(c,1160,690,1160,330,INK,16); rrect(c,1130,240,560,170,16); fillstroke(c,hexc("F2C94C"),10); T(c,"DEPOT",1410,360,120,INK,face="Bebas Neue",bold=False); glowc(c,1410,300,420,WARM,.3); c.restore(); person(c,"ruth",620,1440,1.15,mood="worried",look=(.75,-.1),t=t,talk=t<d*.8)
@shot("h2",1)
def _(c,t,d): grad(c,hexc("33406E"),hexc("1A2346"),0,H); glowc(c,960,520,700,AMB2,.35); u=ease_in_out(clamp(t/(d*.7))); [ (c.save(),c.translate(960+q*(470-60*u),930-40*u+4*math.sin(t*8+q)),c.scale(-q,1),openhand(c,0,0,1.45,SKIN["danj"],-.18,sleeve=hexc("39465F")),c.restore()) for q in(-1,1)]
@shot("h5",1)
def _(c,t,d): grad(c,hexc("F2A66B"),hexc("FFE1A8"),0,H); glowc(c,960,900,900,WHITE,.5); skyline(c,t,860,seed=9,col=hexc("8E6F8E"),lit=0); c.rectangle(0,860,W,220); rgba(c,hexc("6E5A78")); c.fill(); line(c,0,860,W,860,INK,8); walker(c,"danj",t,d,640,1180,1030,.70,mood="smile",look=(.3,-.05))

@shot("b8",1)
def _(c,t,d): flat10(c,t,"day",box=True); person(c,"dan",1010,1150,.86,mood="smile" if t<d*.65 else "flat",look=(-.45,.15),t=t,pose="wave" if t<d*.7 else "stand"); table(c,930,hexc("A9744A")); c.save(); c.translate(560,930); rrect(c,-230,-330,460,310,26); fillstroke(c,hexc("8F9AB4"),13); circle(c,0,-180,30,hexc("C9D1E0"),INK,8); rrect(c,-290,-26,580,30,14); fillstroke(c,hexc("6E7896"),11); c.restore()

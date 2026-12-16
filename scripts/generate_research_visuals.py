"""Generate original conceptual illustrations for research articles and private case studies.
No private data, source screenshots, real measurements or production hardware images.
Run: python scripts/generate_research_visuals.py (Pillow + DejaVu Sans).
"""
from pathlib import Path
from PIL import Image, ImageDraw
from math import sin, cos, pi
from generate_project_visuals import font

ROOT=Path(__file__).resolve().parents[1]/"public/images"
W,H=1200,675
BG="#0b1723"
INK="#e8f4f8"
MUTED="#91a9b8"
EDGE="#294657"
CYAN="#56d6e8"
GREEN="#7dd8b2"
VIOLET="#b2a1ef"
GOLD="#efbf79"
ROSE="#f693a0"

def text(d,xy,s,sz=22,fill=INK,bold=False,anchor=None):
    d.text(xy,s,font=font(sz,bold),fill=fill,anchor=anchor)

def roundbox(d,xy,fill="#102536",outline=EDGE,r=20,w=2):
    d.rounded_rectangle(xy,r,fill,outline,w)

def line(d,points,color=EDGE,width=3):
    d.line(points,fill=color,width=width,joint="curve")

def arrow(d,a,b,c=CYAN):
    line(d,[a,b],c,4)
    from math import atan2
    t=atan2(b[1]-a[1],b[0]-a[0])
    d.polygon([b,(b[0]-14*cos(t-.5),b[1]-14*sin(t-.5)),(b[0]-14*cos(t+.5),b[1]-14*sin(t+.5))],fill=c)

def base(label,c):
    image=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(image)
    for x in range(20,W,30):
        for y in range(20,H,30):
            d.ellipse((x,y,x+1,y+1),fill="#203646")
    d.rectangle((0,0,W,7),fill=c)
    text(d,(52,39),label,27,c,True)
    return image,d

def label(d,x,y,s,c=INK):
    text(d,(x,y),s,22,c,True,"mm")

def chip(d,x,y,c):
    roundbox(d,(x-85,y-85,x+85,y+85),outline=c,r=12,w=3)
    roundbox(d,(x-48,y-48,x+48,y+48),fill="#183d4b",outline=c,r=7)
    for i in range(-60,61,30):
        for a,b in [((x+i,y-104),(x+i,y-85)),((x+i,y+85),(x+i,y+104)),((x-104,y+i),(x-85,y+i)),((x+85,y+i),(x+104,y+i))]:
            line(d,[a,b],c,3)

def phone(d,x,y,c):
    roundbox(d,(x-78,y-127,x+78,y+127),fill="#122b3b",outline=c,r=22,w=3)
    line(d,[(x-18,y-110),(x+18,y-110)],c)
    for i in range(3):
        roundbox(d,(x-53,y-68+i*46,x+53,y-32+i*46),fill="#1d3b4a",outline=EDGE,r=6)
        d.ellipse((x-42,y-57+i*46,x-30,y-45+i*46),fill=c)
        line(d,[(x-20,y-51+i*46),(x+32,y-51+i*46)],MUTED,2)

def board(d,x,y,c):
    roundbox(d,(x-135,y-88,x+135,y+88),outline=c,r=12,w=3)
    for i in range(-100,101,25): line(d,[(x+i,y-60),(x+i,y+60)],EDGE,1)
    for i in range(-50,51,25): line(d,[(x-110,y+i),(x+110,y+i)],EDGE,1)
    line(d,[(x-100,y+42),(x-55,y-8),(x-22,y+15),(x+28,y-42),(x+93,y-20)],c,5)
    d.ellipse((x+63,y+18,x+107,y+62),outline=MUTED,width=3)

def radar(d,x,y,c):
    for radius in [40,78,116]:
        d.ellipse((x-radius,y-radius,x+radius,y+radius),outline=EDGE,width=3)
    for angle in [0,pi/2,pi,3*pi/2]:
        line(d,[(x,y),(x+116*cos(angle),y+116*sin(angle))],EDGE,2)
    line(d,[(x,y),(x+100,y-65)],c,3)
    for dx,dy in [(32,-48),(-55,25),(63,50)]:
        d.ellipse((x+dx-7,y+dy-7,x+dx+7,y+dy+7),fill=c)

def map_tile(d,x,y,c):
    roundbox(d,(x-135,y-104,x+135,y+104),outline=EDGE,r=15)
    for dx in [-90,-45,0,45,90]: line(d,[(x+dx,y-100),(x+dx-25,y+100)],EDGE,1)
    for dy in [-65,-25,15,55]: line(d,[(x-130,y+dy),(x+130,y+dy+20)],EDGE,1)
    d.polygon([(x-105,y-50),(x-25,y-65),(x+5,y-15),(x-42,y+65),(x-100,y+35)],fill="#1b4b49",outline=c,width=3)
    d.polygon([(x+14,y-32),(x+100,y-52),(x+110,y+40),(x+38,y+65)],fill="#1d3d4a",outline=c,width=3)

def globe(d,x,y,c):
    d.ellipse((x-105,y-105,x+105,y+105),fill="#142e3c",outline=c,width=3)
    for dy in [-45,0,45]: line(d,[(x-95,y+dy),(x+95,y+dy)],EDGE,2)
    d.ellipse((x-42,y-103,x+42,y+103),outline=EDGE,width=2)
    line(d,[(x,y-103),(x,y+103)],EDGE,2)
    d.polygon([(x-68,y-35),(x-33,y-60),(x+15,y-36),(x-5,y+8),(x-47,y+34),(x-62,y+8)],fill=c)
    d.polygon([(x+35,y+10),(x+74,y+20),(x+55,y+65),(x+22,y+39)],fill=c)

def eye(d,x,y,c):
    d.ellipse((x-113,y-113,x+113,y+113),fill="#173242",outline=c,width=3)
    origin=(x-40,y-8)
    for deg in [-160,-120,-70,-25,25,60,108,145]:
        a=deg*pi/180
        points=[origin,(x+45*cos(a-.18),y+45*sin(a-.18)),(x+94*cos(a),y+94*sin(a))]
        line(d,points,c,5)
        bx,by=points[1]
        line(d,[(bx,by),(x+88*cos(a+.42),y+88*sin(a+.42))],c,2)
    d.ellipse((origin[0]-15,origin[1]-15,origin[0]+15,origin[1]+15),fill="#d8ebef",outline=c)

def db(d,x,y,c):
    d.rectangle((x-94,y-74,x+94,y+67),fill="#183442",outline=c,width=3)
    d.ellipse((x-94,y+35,x+94,y+103),fill="#183442",outline=c,width=3)
    d.ellipse((x-94,y-109,x+94,y-42),fill="#244d55",outline=c,width=3)
    for i in [-10,38]: d.arc((x-94,y+i-40,x+94,y+i+24),0,180,fill=c,width=3)

def gateway(d,x,y,c):
    roundbox(d,(x-90,y-57,x+90,y+76),outline=c,r=12,w=3)
    line(d,[(x,y-57),(x,y-125)],c,5)
    for a in [34,65,96]:
        d.arc((x-a,y-125-a,x+a,y-125+a),205,335,fill=c,width=3)
    for i in [-40,0,40]: d.ellipse((x+i-6,y+35,x+i+6,y+47),fill=c)

def tag(d,x,y,c):
    d.polygon([(x-69,y-56),(x+23,y-56),(x+65,y-14),(x+65,y+85),(x-69,y+85)],fill="#173b47",outline=c,width=3)
    d.ellipse((x-16,y-39,x+15,y-8),outline=c,width=3)
    for i in [12,28,44]: line(d,[(x-39,y+i),(x+35,y+i)],c,3)

def waveform(d,x,y,c):
    for i in range(14):
        a=15+abs(sin(i*.9))*76
        line(d,[(x+(i-6.5)*15,y-a),(x+(i-6.5)*15,y+a)],c,5)

def grid(d,x,y,c):
    for r in range(5):
        for col in range(7):
            left=x-126+col*36; top=y-90+r*36
            missing=(r*11+col*7)%8==0
            roundbox(d,(left,top,left+30,top+30),fill=BG if missing else "#265160",outline=c if not missing else EDGE,r=3)
            if missing: line(d,[(left+5,top+5),(left+25,top+25)],ROSE,2)

def cluster(d,x,y,c):
    for j,(dx,dy) in enumerate([(-55,-36),(45,-40),(-7,57)]):
        for i in range(9):
            a=i*2.399+radians(j*10); rr=7+i*4
            px=x+dx+cos(a)*rr;py=y+dy+sin(a)*rr
            d.ellipse((px-5,py-5,px+5,py+5),fill=[c,VIOLET,GOLD][j])
def radians(t): return t*pi/180

def render(group,slug,kicker,nodes,c,mode="flow"):
    im,d=base(kicker,c)
    if mode=="forecast":
        roundbox(d,(78,125,1122,566),outline=EDGE)
        for i in range(1,7): line(d,[(120,145+i*57),(1080,145+i*57)],EDGE,1)
        points=[(130+i*39,370-55*sin(i*1.17)-i*6) for i in range(15)]
        line(d,points,c,5)
        mark=points[-1][0];line(d,[(mark,156),(mark,511)],MUTED,2)
        for shift,col in [(-55,VIOLET),(0,c),(70,GOLD)]:
            fut=[points[-1]]+[(mark+i*39,points[-1][1]-i*10+shift*(i/9)+15*sin(i)) for i in range(1,10)]
            line(d,fut,col,4)
        label(d,340,598,"Observed history",MUTED);label(d,875,598,"Candidate forecasts",c)
    elif mode=="temporal":
        roundbox(d,(68,135,1132,560))
        for y,l,intervals in [(239,"Enrollment",[(330,520),(530,790),(800,1050)]),(360,"Record history",[(330,640),(650,1050)])]:
            text(d,(102,y),l,22,MUTED,True,"lm")
            for a,b in intervals: roundbox(d,(a,y-24,b,y+24),fill="#1d4954",outline=c,r=8)
        line(d,[(330,460),(1050,460)],c,3)
        for i in range(5):
            x=330+i*180;line(d,[(x,450),(x,470)],c,2)
            label(d,x,498,["2023","2024","2025","2026","2027"][i],MUTED)
        label(d,600,610,"Validity periods and consistent history",c)
    else:
        n=len(nodes)
        xs=[300,900] if n==2 else [205,600,995]
        for i,(icon,name) in enumerate(nodes):
            x=xs[i]
            roundbox(d,(x-153,155,x+153,513),outline=EDGE,r=25)
            icon(d,x,325,c)
            label(d,x,554,name)
            if i<n-1: arrow(d,(x+158,325),(xs[i+1]-158,325),c)
    out=ROOT/group/slug/"cover.webp"
    out.parent.mkdir(parents=True,exist_ok=True)
    im.save(out,"WEBP",quality=82,method=6)

if __name__=="__main__":
    render("blog","medical-segmentation-foundation-models","MEDICAL IMAGE SEGMENTATION",[(cluster,"Broad representations"),(chip,"Compact model"),(eye,"Vessel structure")],CYAN)
    render("blog","edge-ai-beyond-the-cloud","ON-DEVICE INFERENCE",[(eye,"Image input"),(chip,"Edge runtime"),(phone,"Local result")],GREEN)
    render("blog","satellite-data-stac-2026","EARTH OBSERVATION",[(globe,"Scene catalog"),(map_tile,"Field geometry"),(grid,"Quality-masked pixels")],GREEN)
    render("blog","webgpu-browser-simulation","BROWSER SIMULATION",[(radar,"Simulation ticks"),(chip,"GPU pipeline"),(board,"Rendered frame")],VIOLET)
    render("blog","postgresql-temporal-data-systems","TEMPORAL DATA INTEGRITY",[],GOLD,"temporal")
    render("blog","timesfm-zero-shot-forecasting","ZERO-SHOT FORECASTING",[],CYAN,"forecast")
    render("blog","distributed-training-small-models","DISTRIBUTED ML SYSTEMS",[(chip,"GPU worker A"),(db,"Gradient sync"),(chip,"GPU worker B")],VIOLET)
    render("blog","local-first-learning-workspaces","LOCAL-FIRST COLLABORATION",[(board,"Local lesson A"),(db,"Sync history"),(board,"Local lesson B")],GOLD)
    render("blog","lorawan-livestock-device-fleet","LOW-POWER FIELD TELEMETRY",[(tag,"Wearable"),(gateway,"Gateway"),(phone,"Local records")],GREEN)
    render("projects","terrapulse","FARM INTELLIGENCE",[(map_tile,"Mapped fields"),(globe,"Scene discovery"),(phone,"Scouting")],GREEN)
    render("projects","talamu","INTERACTIVE TEACHING",[(board,"Teaching canvas"),(db,"Local lessons"),(phone,"Portable workspace")],GOLD)
    render("projects","shuleyangu","EDUCATION SYSTEMS",[(phone,"Mobile access"),(db,"Records"),(board,"Learning tools")],CYAN)
    render("projects","chunga","LIVESTOCK IoT CONCEPT",[(tag,"Animal wearable"),(gateway,"Farm gateway"),(radar,"Herd visibility")],GREEN)
    render("projects","cvisionmobile","MOBILE VISION PROTOTYPE",[(phone,"Camera workflow"),(chip,"Local processing"),(grid,"Attendance view")],VIOLET)
    render("projects","risa-ke","SEMANTIC ANALYTICS",[(waveform,"Text signals"),(cluster,"Representations"),(board,"Aggregate trends")],ROSE)
    render("projects","tazari","DATA AUDIT RESEARCH",[(db,"Candidate data"),(grid,"Coverage checks"),(board,"Baseline evaluation")],CYAN)

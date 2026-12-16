"""Generate the portfolio's evidence-led project graphics (not product screenshots).

Usage: python scripts/generate_project_visuals.py
Requires Pillow and DejaVu Sans fonts (DEJAVU_FONT_DIR may be set).
Sources and definitions: docs/project-visuals.md.
"""
from pathlib import Path
from os import environ
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1] / "public/images/projects"
W, H = 1600, 900
FONT_DIR = Path(environ.get("DEJAVU_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
C = {"ink": "#f3f7fa", "muted": "#a8b8c7", "panel": "#112333", "edge": "#304657", "track": "#263c4d", "bg": "#0b1723"}

def font(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)

def tx(d, x, y, value, size=34, color=None, bold=False, anchor=None):
    d.text((x, y), value, font=font(size, bold), fill=color or C["ink"], anchor=anchor)

def box(d, x, y, w, h, fill=C["panel"], edge=C["edge"], r=25):
    d.rounded_rectangle((x, y, x+w, y+h), r, fill=fill, outline=edge, width=2)

def canvas(accent, name, kicker):
    # Deliberate dark presentation-card palette, independent of website theme.
    im = Image.new("RGB", (W, H), C["bg"])
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 12), fill=accent)
    d.line((76, 772, W-76, 772), fill=C["edge"], width=2)
    tx(d, 76, 60, name, 37, bold=True)
    tx(d, W-76, 66, kicker, 26, accent, anchor="ra")
    return im, d

def source(d, label):
    tx(d, 76, 804, label, 23, C["muted"])

def save(im, project, filename):
    target = ROOT / project / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    im.save(target, quality=92, method=6)

def bar(d, x, y, w, fraction, color, h=24):
    d.rounded_rectangle((x,y,x+w,y+h),h//2,fill=C["track"])
    if fraction > 0:
        d.rounded_rectangle((x,y,x+int(w*fraction),y+h),h//2,fill=color)

def arrow(d, a, b, color):
    d.line((a,b), fill=color, width=4)
    x,y=b; ax,ay=a
    if abs(x-ax) >= abs(y-ay):
        direction=1 if x>ax else -1
        d.polygon([(x,y),(x-13*direction,y-8),(x-13*direction,y+8)],fill=color)
    else:
        direction=1 if y>ay else -1
        d.polygon([(x,y),(x-8,y-13*direction),(x+8,y-13*direction)],fill=color)

# RetinaVessel: actual values from the release model card.
cyan="#74e0df"
im,d=canvas(cyan,"RetinaVessel AI","Retinal vessel segmentation · v1.0.1")
tx(d,76,169,"Efficient models.",58,bold=True)
tx(d,76,249,"Measured results.",58,bold=True)
tx(d,76,359,"Lite U-Net",45,cyan,bold=True)
tx(d,76,424,"236,156 parameters",36)
tx(d,76,476,"~1 MB checkpoint",36)
tx(d,76,566,"Research-only segmentation",27,C["muted"])
tx(d,76,608,"Not for clinical decision-making",27,C["muted"])
box(d,755,154,769,569)
tx(d,795,190,"Cross-dataset mean Dice",39,bold=True)
tx(d,795,246,"Preselected configuration · 3 seeds",27,C["muted"])
for i,(label,val) in enumerate([("FIVES",.8110),("HRF",.7498),("CHASE_DB1",.7168)]):
    y=333+i*115
    tx(d,795,y,label,33)
    tx(d,1480,y,f"{val:.4f}",33,cyan,bold=True,anchor="ra")
    bar(d,795,y+54,685,val,cyan)
source(d,"Source: Release v1.0.1 model card · mean Dice on a 0–1 scale")
save(im,"retinavessel-ai","cover.webp")

im,d=canvas(cyan,"RetinaVessel AI","Inference workflow · research use")
tx(d,76,160,"From fundus image to vessel mask",60,bold=True)
tx(d,76,241,"Native-resolution tiled inference restores a full-image prediction.",34,C["muted"])
for x,heading,sub in [(76,"Fundus image","RGB input"),(570,"Lite U-Net","384 px tiles"),(1064,"Vessel mask","Binary or overlay")]:
    box(d,x,340,460,340)
    tx(d,x+30,373,heading,36,bold=True)
    tx(d,x+30,420,sub,28,C["muted"])
# abstract tile-grid diagram; deliberately no fabricated clinical image.
for x,n in [(76,3),(570,4)]:
    for row in range(n):
        for col in range(n):
            size=45 if n==3 else 36
            start=x+151 if n==3 else x+145
            d.rounded_rectangle((start+col*(size+5),503+row*(size+5),start+col*(size+5)+size,503+row*(size+5)+size),5,fill="#1a4c58",outline=cyan,width=2)
# simple non-data schematic of a segmentation tree.
origin=(1295,650)
for end in [(1168,511),(1210,527),(1281,505),(1368,510),(1420,554)]:
    mid=((origin[0]+end[0])//2,588)
    d.line((origin,mid,end),fill=cyan,width=7,joint="curve")
    d.ellipse((end[0]-5,end[1]-5,end[0]+5,end[1]+5),fill=cyan)
arrow(d,(536,510),(570,510),cyan);arrow(d,(1030,510),(1064,510),cyan)
source(d,"Schematic, not medical imagery · 64 px overlap, threshold 0.5 · Source: model card")
save(im,"retinavessel-ai","inference-workflow.webp")

# Maize: inventory from the milestone-one dataset audit. No accuracy claims.
green="#a8e187"
im,d=canvas(green,"Maize Edge AI","Dataset audit · research in progress")
tx(d,76,164,"4,228",114,green,bold=True)
tx(d,76,296,"maize images audited",48,bold=True)
tx(d,76,399,"Controlled-to-field transfer",36)
tx(d,76,454,"PlantVillage → PlantDoc",36,C["muted"])
tx(d,76,579,"Split freeze blocked",30,green,bold=True)
tx(d,76,625,"Pending expert label review",27,C["muted"])
box(d,810,155,714,569)
tx(d,850,192,"Dataset size",42,bold=True)
tx(d,850,255,"All configured images decoded",27,C["muted"])
for i,(label,val,col) in enumerate([("PlantVillage",3852,green),("Cropped PlantDoc",376,"#6f9de1")]):
    y=355+i*154
    tx(d,850,y,label,32)
    tx(d,1484,y,f"{val:,}",33,col,bold=True,anchor="ra")
    bar(d,850,y+57,634,val/4228,col,29)
source(d,"Source: Milestone 1 dataset audit (24 Aug 2026) · inventory, not model performance")
save(im,"maize-edge-ai","cover.webp")

im,d=canvas(green,"Maize Edge AI","Class inventory · image counts")
tx(d,76,160,"Controlled vs field-domain images",56,bold=True)
tx(d,76,242,"The field dataset is smaller and has no healthy class in this inventory.",31,C["muted"])
tx(d,76,321,"Proposed normalized label",29,C["muted"],bold=True)
tx(d,698,321,"PlantVillage",29,green,bold=True)
tx(d,1144,321,"Cropped PlantDoc",29,"#8fb7f2",bold=True)
for i,(label,a,b) in enumerate([("Gray leaf spot",513,68),("Healthy",1162,None),("Leaf blight",985,192),("Rust",1192,116)]):
    y=380+i*83
    tx(d,76,y,label,32,bold=True)
    bar(d,698,y+10,260,a/1200,green)
    tx(d,1090,y,f"{a:,}",30,anchor="ra")
    if b is not None:
        bar(d,1144,y+10,260,b/1200,"#8fb7f2")
        tx(d,1524,y,str(b),30,anchor="ra")
    else:
        tx(d,1144,y,"Not present",28,C["muted"])
source(d,"Source: dataset_class_counts.csv · bars use same 0–1,200 count scale")
save(im,"maize-edge-ai","class-inventory.webp")

# RotorFrontier: real project architecture, not a simulated screenshot.
amber="#f0bf76"
im,d=canvas(amber,"RotorFrontier","Browser-native real-time simulation")
tx(d,76,160,"A game runtime",61,bold=True)
tx(d,76,234,"built for real time.",61,bold=True)
tx(d,76,353,"60 Hz",92,amber,bold=True)
tx(d,76,465,"Fixed-step flight simulation",36)
tx(d,76,539,"Babylon.js · TypeScript",29,C["muted"])
tx(d,76,584,"WebRTC · IndexedDB",29,C["muted"])
box(d,765,155,759,570)
box(d,949,188,388,97,fill="#263548",edge=amber)
tx(d,1143,238,"React game shell",33,bold=True,anchor="mm")
arrow(d,(1143,286),(1143,335),amber)
box(d,949,335,388,105,fill="#253847",edge=amber)
tx(d,1143,388,"Game runtime",34,bold=True,anchor="mm")
d.line((1143,440,1143,481),fill=amber,width=4)
d.line((894,481,1392,481),fill=amber,width=4)
for x,label1,label2 in [(795,"Flight","model"),(1044,"World","renderer"),(1293,"WebRTC","co-op")]:
    arrow(d,(x+99,481),(x+99,523),amber)
    box(d,x,523,198,150)
    tx(d,x+99,566,label1,28,bold=True,anchor="mm")
    tx(d,x+99,607,label2,25,C["muted"],anchor="mm")
source(d,"Source: RotorFrontier architecture documentation · simplified runtime diagram")
save(im,"rotorfrontier","cover.webp")

im,d=canvas(amber,"RotorFrontier","Nairobi theatre · production alpha")
tx(d,76,160,"Real-world terrain",63,bold=True)
tx(d,76,277,"8.2 × 8.2 km",63,amber,bold=True)
tx(d,76,372,"Playable area in Nairobi",36)
tx(d,76,465,"DEM + matched map imagery",32,C["muted"])
tx(d,76,514,"3 × 3 tile neighbourhood",32,C["muted"])
tx(d,76,563,"Zoom level 13",32,C["muted"])
# Schematic tile neighbourhood, not a map or an in-game screenshot.
box(d,800,155,724,570)
tx(d,840,192,"Terrain tile schematic",34,bold=True)
for row in range(3):
    for col in range(3):
        x=960+col*128;y=277+row*128
        box(d,x,y,117,117,fill="#1c3c43" if (row,col)==(1,1) else "#203445",edge=amber if (row,col)==(1,1) else "#486475",r=11)
        if (row,col)==(1,1):
            d.ellipse((x+41,y+41,x+76,y+76),outline=amber,width=5)
            d.line((x+58,y+25,x+58,y+91),fill=amber,width=2)
            d.line((x+25,y+58,x+91,y+58),fill=amber,width=2)
tx(d,1160,690,"One shared elevation surface",27,C["muted"],anchor="ma")
source(d,"Source: REAL_WORLD_TERRAIN.md · schematic, not actual map imagery")
save(im,"rotorfrontier","terrain.webp")

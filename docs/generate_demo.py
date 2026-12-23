"""Generate the README illustration from the bundled synthetic CSV fixtures."""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from framecheck import load, compare, parse_csv

a, b = (load(ROOT / "examples" / f"{name}.csv", 60) for name in ("before", "after"))
c = compare(a, b)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="640" viewBox="0 0 1120 640" role="img"><title>FrameCheck example based on five synthetic frames per recording</title>', '<rect width="1120" height="640" rx="24" fill="#101722"/>']
def text(x,y,s,size=16,color="#c3d0e3",weight=400):
    parts.append(f'<text x="{x}" y="{y}" font-family="system-ui,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(str(s))}</text>')
def rect(x,y,w,h,c):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}"/>')
text(40,52,"MOBILE FRAMECHECK",30,"#f3f7ff",700)
text(40,82,"Godot mobile · offline comparison · synthetic demo data",17)
for i,(label,first,second,unit) in enumerate([
    ("AVERAGE FPS",a["average_fps"],b["average_fps"],"fps"),
    ("P99 FRAME TIME",a["p99_ms"],b["p99_ms"],"ms"),
    ("OVER BUDGET",a["over_budget_pct"],b["over_budget_pct"],"%"),
]):
    x=40+i*350
    rect(x,110,330,114,"#1b293a")
    text(x+20,140,label,14,"#9daec7",650)
    text(x+20,182,f"{first:.1f} → {second:.1f}",29,"#7ce7ba",720)
    text(x+20,208,unit+" · before → after",13)
rect(40,250,1040,335,"#1b293a")
text(65,285,"FRAME DURATION (ms)",15,"#f3f7ff",700)
text(755,285,"● Before",15,"#f59e74",600);text(885,285,"● After",15,"#7ce7ba",600)
x0,y0,step,scale=115,531,192,6.3
for v in (0,10,20,30):
    y=y0-v*scale
    parts.append(f'<line x1="110" y1="{y}" x2="1044" y2="{y}" stroke="#33455a" />')
    text(76,y+5,v,13)
y=y0-(1000/60)*scale
parts.append(f'<line x1="110" y1="{y}" x2="1044" y2="{y}" stroke="#e8d488" stroke-dasharray="6 6" />')
text(820,y-8,"60 FPS budget · 16.7 ms",13,"#e8d488",600)
for idx,name in enumerate(("before","after")):
    with (ROOT/"examples"/f"{name}.csv").open() as f:
        data=parse_csv(f)
    for i,v in enumerate(data):
        x=x0+i*step+idx*64
        parts.append(f'<rect x="{x}" y="{y0-v*scale}" width="52" height="{v*scale}" rx="5" fill="{["#f59e74","#7ce7ba"][idx]}"/>')
for i in range(5): text(x0+i*step+40,556,f"F{i+1}",12)
text(40,614,"Illustration generated from bundled fixtures; not device benchmark results.",14,"#a6b8d1")
parts.append("</svg>")
(ROOT/"docs"/"comparison.svg").write_text("\n".join(parts),encoding="utf-8")

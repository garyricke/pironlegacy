"""Build bios-media.html (one Letter page, both coaches) from the #b1/#b2 bios in /coach.html.
Run ./media.sh to rebuild every media file."""
import re, pathlib
HERE = pathlib.Path(__file__).parent
page = (HERE / "../../coach.html").read_text()
b1 = re.search(r'<p id="b1">(.*?)</p>', page, re.S).group(1)
b2 = re.search(r'<p id="b2">(.*?)</p>', page, re.S).group(1)
CL = "https://res.cloudinary.com/dsbllwpbh/image/upload"
MIKE = f"{CL}/f_jpg,q_auto:good,c_fill,ar_4:5,g_auto:faces,w_700/v1793304083/bataviail/pages/bulldog-nation/mike/portrait-interview.jpg"
DEN = f"{CL}/f_jpg,q_auto:good,c_fill,ar_4:5,g_auto:faces,w_700/v1787076273/piron-legacy/cards/headcoach-fay.jpg"
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Coach bios: Mike Theriault and Dennis Piron</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&family=Open+Sans:wght@400;600;700&family=Bebas+Neue&display=swap" rel="stylesheet">
<style>
@page{{size:letter;margin:.5in .6in}}
*{{box-sizing:border-box}}
body{{margin:0;font:10.4pt/1.55 'Open Sans',sans-serif;color:#141414;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #AC161D;padding-bottom:10px;margin-bottom:20px}}
.kick{{font:800 8pt/1 'Montserrat',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#AC161D}}
h1{{font:400 30pt/.95 'Bebas Neue',sans-serif;margin:6px 0 0}}
.tag{{font:700 8pt/1.3 'Montserrat',sans-serif;text-align:right;color:#5b5b5b;text-transform:uppercase;letter-spacing:.08em}}
.bio{{display:grid;grid-template-columns:1.75in 1fr;gap:22px;margin-bottom:24px;break-inside:avoid}}
.bio img{{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:4px;display:block}}
.cr{{font-size:7pt;color:#5b5b5b;margin-top:4px}}
h2{{font:400 22pt/1 'Bebas Neue',sans-serif;margin:0}}
.role{{font:800 7.6pt/1 'Montserrat',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#AC161D;margin:5px 0 10px}}
p{{margin:0;text-wrap:pretty}}
.foot{{border-top:1px solid #e4e0d8;padding-top:8px;font-size:8pt;color:#5b5b5b}}
</style></head><body>
<!-- GENERATED from #b1/#b2 in /coach.html by bios.py. -->
<div class="head"><div><div class="kick">Batavia Bulldog Football · Coach bios</div><h1>Mike Theriault &amp; Dennis&nbsp;Piron</h1></div>
<div class="tag">Batavia High School<br>December&nbsp;4,&nbsp;2026</div></div>
<div class="bio"><div><img src="{MIKE}" alt="Mike Theriault"><div class="cr">Photo courtesy of Mike Theriault</div></div>
<div><h2>Mike Theriault</h2><div class="role">Head football coach · Batavia Class of 2009</div><p>{b1}</p></div></div>
<div class="bio"><div><img src="{DEN}" alt="Dennis Piron"><div class="cr">Photo: Ced Jay Photography</div></div>
<div><h2>Dennis Piron</h2><div class="role">Head football coach 2011–2026 · Batavia player 1980–83</div><p>{b2}</p></div></div>
<div class="foot"><b>Media contact:</b> Mark Anderson, Associate Principal, Operations &amp; Athletics, Batavia High School · 630.937.8614 · mark.anderson@bps101.net</div>
</body></html>
"""
(HERE / "bios-media.html").write_text(html)

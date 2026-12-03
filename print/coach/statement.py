"""Build statement-media.html (Coach Piron's full statement, Letter) from statement.txt,
and print the <section id="statement"> paragraphs for coach.html. Text is Dennis's, verbatim:
only typographic quotes are applied."""
import pathlib, html as H
HERE = pathlib.Path(__file__).parent
paras = [p.strip() for p in (HERE / "statement.txt").read_text().splitlines() if p.strip()]
def typo(t): return H.escape(t, quote=False).replace("'", "’")
body = "\n".join(f"<p>{typo(p)}</p>" for p in paras)
DEN = "https://res.cloudinary.com/dsbllwpbh/image/upload/f_jpg,q_auto:good,c_fill,ar_4:5,g_auto:faces,w_500/v1787076273/piron-legacy/cards/headcoach-fay.jpg"
doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Statement from Coach Dennis Piron</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&family=Open+Sans:wght@400;600;700&family=Bebas+Neue&display=swap" rel="stylesheet">
<style>
@page{{size:letter;margin:.5in .65in}}
body{{margin:0;font:10.6pt/1.58 'Open Sans',sans-serif;color:#141414;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #AC161D;padding-bottom:10px;margin-bottom:18px}}
.kick{{font:800 8pt/1 'Montserrat',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#AC161D}}
h1{{font:400 30pt/.95 'Bebas Neue',sans-serif;margin:6px 0 0}}
.tag{{font:700 8pt/1.3 'Montserrat',sans-serif;text-align:right;color:#5b5b5b;text-transform:uppercase;letter-spacing:.08em}}
.photo{{float:right;width:1.6in;margin:0 0 10px 18px}}
.photo img{{width:100%;border-radius:4px;display:block}}
.photo div{{font-size:7pt;color:#5b5b5b;margin-top:4px}}
p{{margin:0 0 .8em;text-wrap:pretty}}
.sig{{font:400 20pt/1 'Bebas Neue',sans-serif;color:#AC161D;margin-top:14px}}
.sig span{{display:block;font:700 7.6pt/1.4 'Montserrat',sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#5b5b5b;margin-top:4px}}
.foot{{clear:both;border-top:1px solid #e4e0d8;padding-top:8px;margin-top:16px;font-size:8pt;color:#5b5b5b}}
</style></head><body>
<!-- GENERATED from statement.txt by statement.py. -->
<div class="head"><div><div class="kick">Batavia Bulldog Football · Statement</div><h1>From Coach Dennis&nbsp;Piron</h1></div>
<div class="tag">Batavia High School<br>December&nbsp;4,&nbsp;2026</div></div>
<div class="photo"><img src="{DEN}" alt="Dennis Piron"><div>Photo: Ced Jay Photography</div></div>
{body}
<div class="sig">Dennis Piron<span>Batavia head football coach, 2011–2026</span></div>
<div class="foot"><b>Media contact:</b> Mark Anderson, Associate Principal, Operations &amp; Athletics, Batavia High School · 630.937.8614 · mark.anderson@bps101.net</div>
</body></html>
"""
(HERE / "statement-media.html").write_text(doc)
(HERE / "statement-section.html").write_text(body)

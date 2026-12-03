"""Build fact-sheet.html (Letter, print-ready) from the fact table in /coach.html.
Edit the table in coach.html, then run ./fact-sheet.sh, which calls this and prints the PDF."""
import re, pathlib
HERE = pathlib.Path(__file__).parent
page = (HERE / "../../coach.html").read_text()
sec = re.search(r'<section id="facts">(.*?)</section>', page, re.S).group(1)
table = re.search(r'<table class="facts">.*?</table>', sec, re.S).group(0)
table = re.sub(r' target="_blank" rel="noopener"', '', table).replace('head-coach', 'head\u2011coach')

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fact sheet: Mike Theriault named Batavia head football coach</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&family=Open+Sans:wght@400;600;700&family=Bebas+Neue&display=swap" rel="stylesheet">
<style>
@page{{size:letter;margin:.45in .55in .45in}}
:root{{--red:#AC161D;--gold:#FACC08;--ink:#141414;--muted:#5b5b5b;--line:#e4e0d8}}
*{{box-sizing:border-box}}
body{{margin:0;font:8.8pt/1.34 'Open Sans',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid var(--red);padding-bottom:10px;margin-bottom:6px}}
.kick{{font:800 8pt/1 'Montserrat',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--red)}}
h1{{font:400 28pt/.95 'Bebas Neue',sans-serif;margin:6px 0 0;letter-spacing:.01em;text-wrap:balance}}
.tag{{font:700 8pt/1.3 'Montserrat',sans-serif;text-align:right;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}}
.note{{font-size:8.4pt;color:var(--muted);margin:6px 0 9px;text-wrap:pretty}}
.chk{{background:#e4f0ff;border-bottom:1px dashed #36c;padding:0 .1em}}
table{{width:100%;border-collapse:collapse}}
th{{font:800 7.6pt/1 'Montserrat',sans-serif;letter-spacing:.12em;text-transform:uppercase;text-align:left;color:#fff;background:var(--ink);padding:7px 8px}}
td{{padding:3.5px 8px;border-bottom:1px solid var(--line);vertical-align:top;text-wrap:pretty}}
tr{{break-inside:avoid}}
tr:nth-child(even) td{{background:#faf8f3}}
td:first-child{{font-weight:700;width:24%}}
td:last-child{{width:26%;font-size:7.9pt;color:var(--muted)}}
a{{color:var(--red);text-decoration:none}}
.foot{{margin-top:10px;padding-top:8px;border-top:1px solid var(--line);font-size:8pt;color:var(--muted);display:flex;justify-content:space-between;gap:20px}}
</style>
</head>
<body>
<!-- GENERATED from the fact table in /coach.html by fact-sheet.py. Edit coach.html, then run ./fact-sheet.sh. -->
<div class="head">
  <div><div class="kick">Batavia Bulldog Football · Fact sheet</div>
  <h1>Mike Theriault named head coach, succeeding Dennis&nbsp;Piron</h1></div>
  <div class="tag">Draft<br>Embargoed until BHS&nbsp;announces</div>
</div>
<p class="note">Every number in the press kit, with where it came from. <span class="chk">Blue</span> marks a fact still to be confirmed before&nbsp;release.</p>
{table}
<div class="foot"><span><b>Media contact:</b> Mark Anderson, Associate Principal, Operations &amp; Athletics, Batavia High School · 630.937.8614 · mark.anderson@bps101.net</span><span>Full press&nbsp;kit: pironlegacy.org/coach</span></div>
</body>
</html>
"""
(HERE / "fact-sheet.html").write_text(html)

# ── Media version: what reporters get from the media email. No draft label, no
# confirm highlights, no source column, and no internal-only rows.
DROP = ("Playoff streak",)
rows = re.findall(r"<tr>.*?</tr>", table, re.S)
keep = []
for r in rows:
    if any(f"<td>{d}</td>" in r for d in DROP): continue
    r = re.sub(r'<span class="chk">(.*?)</span>', r"\1", r, flags=re.S)
    r = re.sub(r"<t([dh])>(?:(?!<t[dh]>).)*?</t\1></tr>$", "</tr>", r, flags=re.S)  # drop last cell
    keep.append(r)
mtable = '<table class="facts">' + "\n".join(keep) + "</table>"
media = html.replace(table, mtable)
media = media.replace('<div class="tag">Draft<br>Embargoed until BHS&nbsp;announces</div>', '<div class="tag">Batavia High School<br>December&nbsp;4,&nbsp;2026</div>')
media = re.sub(r'<p class="note">.*?</p>', '<p class="note">Key facts for the December&nbsp;4,&nbsp;2026 announcement that Mike Theriault succeeds Dennis Piron as Batavia’s head football&nbsp;coach.</p>', media, flags=re.S)
media = media.replace("td:last-child{{width:26%;font-size:7.9pt;color:var(--muted)}}", "")
media = media.replace("td:last-child{width:26%;font-size:7.9pt;color:var(--muted)}", "td:first-child{width:30%}")
media = media.replace('<span>Full press&nbsp;kit: pironlegacy.org/coach</span>', '')
(HERE / "fact-sheet-media.html").write_text(media)

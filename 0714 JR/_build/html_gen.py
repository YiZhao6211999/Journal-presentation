"""Reusable HTML journal-reading generator.

Features (per project skill + user request):
  - scroll-snap slides, dot nav, progress bar, keyboard / clicker nav
  - big fonts, few words
  - EVERY content block has a hidden .source-text (double-click -> original paper excerpt)
  - NEW spotlight popup ("跳出式框框"): figures & key tables carry a 🔍 button that opens a
    modal with an enlarged zoom of the figure + the key conclusion
  - inline editing, presenter mode, html2canvas PDF + PPTX download, fade-in
Slides are described as a list of dicts; see build_paper*.py for usage.
"""
import base64, html, os


def esc(s):
    return html.escape(str(s), quote=True)


def _src(source, paraphrase=False):
    if not source:
        return ""
    tag = ' data-type="paraphrase"' if paraphrase else ""
    return f'<div class="source-text"{tag}><blockquote>{esc(source)}</blockquote></div>'


def card(items, source=None, paraphrase=False, cls=""):
    lis = "".join(f"<li>{it}</li>" for it in items)
    return (f'<div class="card {cls}"><ul>{lis}</ul>{_src(source, paraphrase)}</div>')


def keypoint(label, text, source=None, paraphrase=False):
    return (f'<div class="key-point"><strong><span class="kp-label">{esc(label)}</span> '
            f'{text}</strong>{_src(source, paraphrase)}</div>')


def highlight(label, text, source=None, paraphrase=False):
    lab = f'<span class="hl-label">{esc(label)}</span> ' if label else ""
    return (f'<div class="highlight-box">{lab}{text}{_src(source, paraphrase)}</div>')


def figure(img, caption, zoom_label, zoom_points, source=None, paraphrase=True, zoom_img=None):
    """A figure that opens a spotlight modal (zoom + conclusion) on 🔍 click."""
    zi = zoom_img or img
    pts = "||".join(zoom_points)
    return (f'<div class="figure-container has-source has-spotlight" '
            f'data-zoom="{esc(zi)}" data-zlabel="{esc(zoom_label)}" data-zpoints="{esc(pts)}">'
            f'<button class="spot-btn" onclick="openSpotlight(this,event)">🔍 重點 Spotlight</button>'
            f'<img src="{esc(img)}" alt="{esc(caption)}">'
            f'<div class="figure-caption">{esc(caption)}</div>'
            f'{_src(source, paraphrase)}</div>')


def html_table(headers, rows, caption=None, source=None, paraphrase=False,
               spotlight=None):
    """rows: list of list; cell str or ('sig', text) for red, ('hi', text) for gold.
    spotlight: optional (label, [points], zoom_img) to add a 🔍 popup."""
    thead = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = ""
    for r in rows:
        tds = ""
        for c in r:
            if isinstance(c, tuple):
                k, v = c
                cls = {"sig": "sig", "hi": "hi", "gd": "gd"}.get(k, "")
                tds += f'<td class="{cls}">{esc(v)}</td>'
            else:
                tds += f"<td>{esc(c)}</td>"
        body += f"<tr>{tds}</tr>"
    cap = f'<div class="figure-caption">{esc(caption)}</div>' if caption else ""
    if spotlight:
        lab, pts, zi = spotlight
        btn = '<button class="spot-btn" onclick="openSpotlight(this,event)">🔍 重點 Spotlight</button>'
        return (f'<div class="table-wrap has-source has-spotlight" data-zoom="{esc(zi)}" '
                f'data-zlabel="{esc(lab)}" data-zpoints="{esc("||".join(pts))}">{btn}'
                f'<table class="data-table"><thead><tr>{thead}</tr></thead>'
                f'<tbody>{body}</tbody></table>{cap}{_src(source, paraphrase)}</div>')
    return (f'<div class="table-wrap has-source"><table class="data-table">'
            f'<thead><tr>{thead}</tr></thead><tbody>{body}</tbody></table>'
            f'{cap}{_src(source, paraphrase)}</div>')


# ---------------- slide builders ----------------

def slide_title(meta):
    tags = "".join(f'<span class="ttag">{esc(t)}</span>' for t in meta["tags"])
    return f'''<section class="slide title-slide">
  <div class="title-occasion">{esc(meta["occasion"])}</div>
  <h1 class="title-main">{esc(meta["title"])}</h1>
  <div class="title-authors">{esc(meta["authors"])}</div>
  <div class="title-journal">{esc(meta["journal"])}</div>
  <div class="title-tags">{tags}</div>
  <div class="title-presenter"><span class="presenter-info">Presenter: <b>{esc(meta["presenter"])}</b>
     &nbsp;&nbsp;|&nbsp;&nbsp; Supervisor: <b>{esc(meta["supervisor"])}</b></span></div>
  <div class="slide-counter">1 / {meta["N"]}</div>
</section>'''


def slide_outline(items, n, idx):
    lis = ""
    for i, it in enumerate(items):
        lis += (f'<div class="outline-item"><span class="outline-num">{i+1}</span>'
                f'<span class="outline-text">{esc(it)}</span></div>')
    return f'''<section class="slide">
  <div class="section-header">Outline <span class="sh-sub">簡報大綱</span></div>
  <div class="outline-grid">{lis}</div>
  <div class="slide-counter">{idx} / {n}</div>
</section>'''


def slide_content(title, sub, blocks_html, n, idx, inner_cls=""):
    return f'''<section class="slide">
  <div class="section-header">{esc(title)}{f' <span class="sh-sub">{esc(sub)}</span>' if sub else ''}</div>
  <div class="slide-inner {inner_cls}">{blocks_html}</div>
  <div class="slide-counter">{idx} / {n}</div>
</section>'''


def slide_figure(title, sub, fig_html, n, idx):
    return f'''<section class="slide">
  <div class="section-header">{esc(title)}{f' <span class="sh-sub">{esc(sub)}</span>' if sub else ''}</div>
  <div class="slide-inner center-inner">{fig_html}</div>
  <div class="slide-counter">{idx} / {n}</div>
</section>'''


def slide_ending(meta, pearl):
    return f'''<section class="slide ending-slide">
  <h1 class="ending-title">Thank You</h1>
  <div class="ending-subtitle">Questions &amp; Discussion</div>
  <div class="ending-pearl"><span class="kp-label">Take-home</span> {esc(pearl)}</div>
  <div class="ending-info">{esc(meta["presenter"])} &nbsp;|&nbsp; Supervisor: {esc(meta["supervisor"])}</div>
  <div class="slide-counter">{meta["N"]} / {meta["N"]}</div>
</section>'''


# ---------------- assemble document ----------------

def build_html(meta, slides_html, primary="#1B365D", accent="#C02A2A"):
    n = meta["N"]
    dots = "".join(f'<button class="dot" data-i="{i}" title="Slide {i+1}"></button>' for i in range(n))
    return TEMPLATE.replace("__PRIMARY__", primary).replace("__ACCENT__", accent) \
        .replace("__TITLE__", esc(meta["title"][:70])) \
        .replace("__SLIDES__", slides_html).replace("__DOTS__", dots)


def make_portable(html_path, img_dir, out_path):
    import re
    with open(html_path, encoding="utf-8") as f:
        h = f.read()
    for fn in set(re.findall(r'(?:src|data-zoom)="presentation_images/([^"]+)"', h)):
        fp = os.path.join(img_dir, fn)
        if os.path.exists(fp):
            with open(fp, "rb") as im:
                b64 = base64.b64encode(im.read()).decode()
            mime = "image/png" if fn.lower().endswith("png") else "image/jpeg"
            h = h.replace(f'presentation_images/{fn}', f'data:{mime};base64,{b64}')
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(h)
    print("portable ->", out_path, f"({os.path.getsize(out_path)//1024} KB)")


TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<script src="https://cdn.jsdelivr.net/gh/gitbrent/PptxGenJS@3.12.0/dist/pptxgen.bundle.js"></script>
<script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js"></script>
<style>
:root{
  --primary:__PRIMARY__; --primary-light:#2E5B9A; --accent:__ACCENT__;
  --success:#1E7D4F; --gold:#D9A406; --text:#1E293B; --muted:#64748B;
  --bg:#F6F8FB; --card:#FFFFFF; --border:#D5DEEA; --lblue:#E8F0FA;
}
*{box-sizing:border-box;margin:0;padding:0;}
html{font-size:19px;scroll-behavior:smooth;}
body{font-family:-apple-system,"Segoe UI","Noto Sans TC","PingFang TC",Roboto,Arial,sans-serif;
  color:var(--text);background:#0d1a2b;}
.deck{scroll-snap-type:y mandatory;overflow-y:scroll;height:100vh;}
.slide{scroll-snap-align:start;min-height:100vh;height:100vh;width:100%;position:relative;
  display:flex;flex-direction:column;padding:3.2rem 3.6rem 2.4rem;background:var(--bg);overflow:hidden;}
/* progress + nav */
.progress-bar{position:fixed;top:0;left:0;height:4px;background:var(--gold);z-index:60;width:0;transition:width .2s;}
.nav{position:fixed;right:16px;top:50%;transform:translateY(-50%);z-index:55;display:flex;flex-direction:column;gap:9px;}
.dot{width:11px;height:11px;border-radius:50%;border:none;background:#c3cede;cursor:pointer;padding:0;transition:.2s;}
.dot:hover{transform:scale(1.35);}
.dot.active{background:var(--primary);transform:scale(1.3);}
/* title slide */
.title-slide{background:linear-gradient(135deg,#16294a 0%,#1B365D 55%,#2E5B9A 100%);color:#fff;
  justify-content:center;border-left:14px solid var(--gold);}
.title-occasion{color:var(--gold);font-weight:700;font-size:1.05rem;letter-spacing:.5px;margin-bottom:1.4rem;}
.title-main{font-size:2.7rem;line-height:1.18;font-weight:800;max-width:92%;}
.title-authors{margin-top:1.8rem;font-style:italic;color:var(--lblue);font-size:1.15rem;}
.title-journal{margin-top:.5rem;color:#B8C9E0;font-size:1rem;}
.title-tags{margin-top:1.7rem;display:flex;gap:.7rem;flex-wrap:wrap;}
.ttag{background:var(--primary-light);border:1px solid var(--gold);color:#fff;font-weight:700;
  font-size:.85rem;padding:.4rem .9rem;border-radius:20px;}
.title-presenter{margin-top:2.4rem;padding-top:1.3rem;border-top:1px solid #4A6A93;color:#9FB4D1;font-size:1rem;}
.title-presenter b{color:#fff;}
/* section header */
.section-header{font-size:1.85rem;font-weight:800;color:var(--primary);padding-bottom:.7rem;
  border-bottom:3px solid var(--gold);margin-bottom:1.5rem;flex:0 0 auto;}
.sh-sub{font-size:1.05rem;color:var(--muted);font-weight:600;margin-left:.5rem;}
.slide-inner{flex:1 1 auto;display:flex;flex-direction:column;gap:1.1rem;justify-content:center;min-height:0;}
.center-inner{align-items:center;justify-content:center;}
/* cards */
.card{background:var(--card);border:1px solid var(--border);border-left:6px solid var(--primary-light);
  border-radius:12px;padding:1.3rem 1.6rem;box-shadow:0 2px 10px rgba(20,40,80,.06);position:relative;}
.card ul{list-style:none;display:flex;flex-direction:column;gap:.85rem;}
.card li{font-size:1.28rem;line-height:1.4;padding-left:1.6rem;position:relative;}
.card li::before{content:"▸";color:var(--gold);font-weight:800;position:absolute;left:0;}
.card li b{color:var(--primary);}
.sig,.card li .sig{color:var(--accent);font-weight:800;}
.pos{color:var(--success);font-weight:800;}
/* key point / highlight */
.key-point{background:var(--primary);color:#fff;border-radius:12px;padding:1.15rem 1.5rem;
  font-size:1.28rem;line-height:1.4;position:relative;border-left:7px solid var(--gold);}
.key-point .kp-label{color:var(--gold);font-weight:800;margin-right:.4rem;}
.highlight-box{background:#FDF6E3;border-radius:12px;padding:1.05rem 1.4rem;font-size:1.2rem;line-height:1.4;
  border-left:7px solid var(--gold);position:relative;}
.hl-label{color:var(--accent);font-weight:800;margin-right:.35rem;}
/* figure */
.figure-container{position:relative;background:var(--card);border:1px solid var(--border);border-radius:14px;
  padding:1.1rem;text-align:center;max-width:88%;box-shadow:0 3px 14px rgba(20,40,80,.08);}
.figure-container img{max-width:100%;max-height:60vh;border-radius:8px;}
.figure-caption{margin-top:.8rem;color:var(--muted);font-size:.92rem;font-style:italic;}
.spot-btn{position:absolute;top:-17px;right:18px;z-index:6;background:var(--gold);color:#3a2c00;border:none;
  font-weight:800;font-size:.85rem;padding:.4rem .85rem;border-radius:20px;cursor:pointer;box-shadow:0 3px 9px rgba(0,0,0,.28);}
.spot-btn:hover{filter:brightness(1.07);}
/* tables */
.table-wrap{position:relative;background:var(--card);border-radius:14px;padding:1.1rem;max-width:96%;
  box-shadow:0 3px 14px rgba(20,40,80,.08);overflow-x:auto;}
.data-table{border-collapse:collapse;width:100%;font-size:1.12rem;}
.data-table th{background:var(--primary);color:#fff;font-weight:700;padding:.75rem .8rem;text-align:center;}
.data-table td{padding:.65rem .8rem;border-bottom:1px solid #e6ecf4;text-align:center;}
.data-table tbody tr:nth-child(even){background:var(--lblue);}
.data-table td.sig{color:var(--accent);font-weight:800;background:#FBE6E6;}
.data-table td.hi{color:#8A6A00;font-weight:800;background:#FCF3D8;}
.data-table td.gd{color:var(--success);font-weight:800;}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem;}
/* source hint */
.has-source{cursor:zoom-in;}
.card.has-source,.key-point,.highlight-box,.figure-container,.table-wrap{}
.has-source::after,.card::after,.key-point::after,.highlight-box::after{
  content:"double-click → 原文 source";position:absolute;bottom:6px;right:12px;font-size:.62rem;
  color:var(--muted);opacity:0;transition:.2s;pointer-events:none;font-style:italic;}
.card:hover::after,.key-point:hover::after,.highlight-box:hover::after,.table-wrap:hover::after{opacity:.55;}
.figure-container.has-source::after{position:absolute;bottom:4px;}
.source-text{display:none;}
/* outline */
.outline-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem 2.4rem;align-content:center;flex:1;}
.outline-item{display:flex;align-items:center;gap:1rem;background:var(--card);border:1px solid var(--border);
  border-radius:10px;padding:.9rem 1.2rem;box-shadow:0 2px 8px rgba(20,40,80,.05);}
.outline-num{flex:0 0 auto;width:2.3rem;height:2.3rem;border-radius:50%;background:var(--primary-light);color:#fff;
  font-weight:800;display:flex;align-items:center;justify-content:center;font-size:1.2rem;}
.outline-text{font-size:1.22rem;font-weight:700;color:var(--text);}
/* ending */
.ending-slide{background:linear-gradient(135deg,#16294a,#1B365D 60%,#2E5B9A);color:#fff;
  align-items:center;justify-content:center;text-align:center;border-left:14px solid var(--gold);}
.ending-title{font-size:4rem;font-weight:800;}
.ending-subtitle{font-size:1.5rem;color:var(--lblue);margin-top:.6rem;}
.ending-pearl{margin-top:2.2rem;background:var(--primary-light);border:1px solid var(--gold);border-radius:14px;
  padding:1.1rem 1.8rem;font-size:1.15rem;font-weight:700;max-width:70%;}
.ending-pearl .kp-label{color:var(--gold);font-weight:800;margin-right:.4rem;}
.ending-info{margin-top:2rem;color:#9FB4D1;font-size:1rem;}
/* counter */
.slide-counter{position:absolute;bottom:14px;right:20px;font-size:14px;color:var(--muted);opacity:.65;}
.title-slide .slide-counter,.ending-slide .slide-counter{color:#8AA4C8;}
/* buttons */
.download-btn{position:fixed;z-index:56;background:var(--primary);color:#fff;border:none;border-radius:24px;
  padding:.6rem 1.05rem;font-weight:700;font-size:.85rem;cursor:pointer;display:flex;align-items:center;gap:.4rem;
  box-shadow:0 3px 10px rgba(0,0,0,.2);}
.download-btn:hover{background:var(--primary-light);}
#pdfBtn{right:20px;bottom:20px;} #pptxBtn{right:20px;bottom:70px;}
.edit-toolbar{position:fixed;left:20px;bottom:20px;z-index:56;display:flex;gap:.5rem;align-items:center;}
.edit-toolbar button{background:var(--primary);color:#fff;border:none;border-radius:24px;padding:.55rem 1rem;
  font-weight:700;font-size:.85rem;cursor:pointer;}
.edit-status{font-size:.75rem;color:#fff;background:rgba(0,0,0,.4);padding:.3rem .6rem;border-radius:12px;display:none;}
.kbd-hint{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:54;color:var(--muted);
  font-size:.72rem;background:rgba(255,255,255,.8);padding:.3rem .8rem;border-radius:12px;}
/* modal */
.modal-overlay{position:fixed;inset:0;background:rgba(10,20,35,.82);z-index:100;display:none;
  align-items:center;justify-content:center;padding:3vh 3vw;}
.modal-overlay.show{display:flex;}
.modal{background:#fff;border-radius:16px;max-width:1000px;width:100%;max-height:92vh;overflow:auto;
  padding:1.8rem 2rem;position:relative;box-shadow:0 20px 60px rgba(0,0,0,.5);}
.modal-close{position:absolute;top:12px;right:16px;border:none;background:none;font-size:1.9rem;cursor:pointer;color:var(--muted);}
.modal-label{color:var(--primary);font-weight:800;font-size:1.15rem;margin-bottom:.9rem;border-bottom:2px solid var(--gold);
  padding-bottom:.5rem;}
.modal blockquote{font-size:1.15rem;line-height:1.6;color:var(--text);border-left:4px solid var(--gold);
  padding:.4rem 0 .4rem 1.2rem;background:#FBFCFE;}
/* spotlight modal */
.spot-modal{max-width:1150px;display:grid;grid-template-columns:1.15fr 1fr;gap:1.5rem;align-items:center;}
.spot-zoom{text-align:center;}
.spot-zoom img{max-width:100%;max-height:74vh;border:4px solid var(--gold);border-radius:10px;}
.spot-info h3{color:var(--gold);font-size:1.3rem;margin-bottom:1rem;}
.spot-info ul{list-style:none;display:flex;flex-direction:column;gap:1rem;}
.spot-info li{font-size:1.3rem;line-height:1.4;padding-left:1.7rem;position:relative;color:var(--text);font-weight:600;}
.spot-info li::before{content:"●";color:var(--gold);position:absolute;left:0;}
.spot-panel{background:var(--primary);color:#fff;border-radius:14px;padding:1.6rem 1.7rem;border-left:8px solid var(--gold);}
.spot-panel li{color:#fff;}
@media(max-width:820px){.spot-modal{grid-template-columns:1fr;}.title-main{font-size:1.9rem;}}
/* edit mode */
body.edit-mode [contenteditable="true"]{outline:1.5px dashed var(--primary-light);outline-offset:3px;border-radius:4px;}
body.edit-mode [contenteditable="true"]:focus{outline:2px solid var(--gold);background:rgba(217,164,6,.08);}
body.edit-mode .figure-container{outline:1.5px dashed var(--accent);}
/* presenter mode */
body.presenter-mode .download-btn,body.presenter-mode .edit-toolbar,body.presenter-mode .kbd-hint,
body.presenter-mode .spot-btn{display:none !important;}
body.presenter-mode{cursor:none;}
body.presenter-mode:active{cursor:default;}
.toast{position:fixed;bottom:26px;left:50%;transform:translateX(-50%);color:#fff;
  padding:.7rem 1.3rem;border-radius:24px;z-index:120;font-size:.85rem;opacity:0;transition:.3s;pointer-events:none;background:#12233b;}
.toast.show{opacity:1;}
.fade-in{opacity:0;transform:translateY(24px);transition:opacity .6s,transform .6s;}
.fade-in.visible{opacity:1;transform:none;}
@media print{.nav,.progress-bar,.download-btn,.edit-toolbar,.kbd-hint,.spot-btn,.slide-counter,.toast{display:none!important;}
  .slide{page-break-after:always;height:100vh;}}
</style>
</head>
<body>
<div class="progress-bar" id="progressBar"></div>
<div class="deck" id="deck">
__SLIDES__
</div>
<div class="nav" id="nav">__DOTS__</div>

<button class="download-btn" id="pdfBtn" onclick="downloadPDF()">⬇ PDF</button>
<button class="download-btn" id="pptxBtn" onclick="downloadPPTX()">⬇ PPTX</button>
<div class="edit-toolbar">
  <button id="editBtn" onclick="toggleEditMode()">✎ Edit</button>
  <span class="edit-status" id="editStatus">Editing…</span>
</div>
<div class="kbd-hint">↑ ↓ / Space / 投影筆 換頁 · P 簡報模式 · 雙擊看原文 · 🔍 看重點</div>

<div class="modal-overlay" id="sourceModal" onclick="if(event.target===this)closeModal('sourceModal')">
  <div class="modal"><button class="modal-close" onclick="closeModal('sourceModal')">&times;</button>
    <div class="modal-label" id="sourceModalLabel">Original Text · 原文</div>
    <div id="sourceModalBody"></div>
  </div>
</div>
<div class="modal-overlay" id="spotModal" onclick="if(event.target===this)closeModal('spotModal')">
  <div class="modal spot-modal"><button class="modal-close" onclick="closeModal('spotModal')">&times;</button>
    <div class="spot-zoom"><img id="spotImg" src="" alt="zoom"></div>
    <div class="spot-panel"><h3 id="spotLabel"></h3><ul id="spotPoints"></ul></div>
  </div>
</div>
<div class="toast" id="toast"></div>

<input type="file" id="imageUploadInput" accept="image/*" style="display:none;">
<script>
const deck=document.getElementById('deck');
const slides=[...document.querySelectorAll('.slide')];
const dots=[...document.querySelectorAll('.dot')];
function current(){let i=Math.round(deck.scrollTop/window.innerHeight);return Math.max(0,Math.min(slides.length-1,i));}
function go(i){i=Math.max(0,Math.min(slides.length-1,i));slides[i].scrollIntoView({behavior:'smooth'});}
deck.addEventListener('scroll',()=>{const i=current();dots.forEach((d,k)=>d.classList.toggle('active',k===i));
  document.getElementById('progressBar').style.width=((i)/(slides.length-1)*100)+'%';},{passive:true});
dots.forEach(d=>d.addEventListener('click',()=>go(+d.dataset.i)));
document.addEventListener('keydown',e=>{
  if(document.activeElement&&document.activeElement.isContentEditable)return;
  if(['ArrowDown','ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(current()+1);}
  else if(['ArrowUp','ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(current()-1);}
  else if(e.key==='Home'){e.preventDefault();go(0);}else if(e.key==='End'){e.preventDefault();go(slides.length-1);}
});
// fade-in
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting)x.target.classList.add('visible');}),{threshold:.15});
document.querySelectorAll('.fade-in').forEach(el=>io.observe(el));
dots[0]&&dots[0].classList.add('active');
// ---- source popup (double click) ----
document.addEventListener('dblclick',e=>{
  if(document.body.classList.contains('edit-mode'))return;
  const blk=e.target.closest('.card,.key-point,.highlight-box,.figure-container,.table-wrap');
  if(!blk)return;const st=blk.querySelector(':scope > .source-text');if(!st)return;
  window.getSelection().removeAllRanges();
  const para=st.getAttribute('data-type')==='paraphrase';
  document.getElementById('sourceModalLabel').textContent=para?'Source Text (Paraphrased) · 摘要':'Original Text · 原文';
  document.getElementById('sourceModalBody').innerHTML=st.innerHTML;
  document.getElementById('sourceModal').classList.add('show');
});
// ---- spotlight popup ----
function openSpotlight(btn,ev){ev.stopPropagation();const c=btn.closest('.has-spotlight');
  document.getElementById('spotImg').src=c.dataset.zoom;
  document.getElementById('spotLabel').textContent=c.dataset.zlabel;
  const ul=document.getElementById('spotPoints');ul.innerHTML='';
  c.dataset.zpoints.split('||').forEach(p=>{const li=document.createElement('li');li.innerHTML=p;ul.appendChild(li);});
  document.getElementById('spotModal').classList.add('show');}
function closeModal(id){document.getElementById(id).classList.remove('show');}
document.addEventListener('keydown',e=>{if(e.key==='Escape'){closeModal('sourceModal');closeModal('spotModal');
  if(document.body.classList.contains('presenter-mode'))document.body.classList.remove('presenter-mode');}});
// ---- presenter mode ----
let cursorTimer;
document.addEventListener('keydown',e=>{if(document.activeElement&&document.activeElement.isContentEditable)return;
  if(e.key==='p'||e.key==='P'||e.key==='F5'){e.preventDefault();document.body.classList.toggle('presenter-mode');
    showToast(document.body.classList.contains('presenter-mode')?'Presenter Mode ON — press P or Esc to exit':'Presenter Mode off');}});
document.addEventListener('mousemove',()=>{document.body.style.cursor='default';clearTimeout(cursorTimer);
  if(document.body.classList.contains('presenter-mode'))cursorTimer=setTimeout(()=>{document.body.style.cursor='none';},2000);});
// ---- toast ----
let toastT;function showToast(m,ms=2200){const t=document.getElementById('toast');t.textContent=m;t.classList.add('show');
  clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('show'),ms);}
// ---- editing ----
const EDIT_SEL='h1,h2,h3,.card li,.card p,.key-point,.figure-caption,.section-header,.outline-num,.outline-text,'+
  '.title-main,.title-authors,.title-journal,.title-occasion,.ttag,.presenter-info,.highlight-box,'+
  '.data-table td,.data-table th,.ending-title,.ending-subtitle,.ending-pearl,.ending-info,.slide-counter';
function enableEditing(){document.querySelectorAll(EDIT_SEL).forEach(el=>el.setAttribute('contenteditable','true'));}
function disableEditing(){document.querySelectorAll('[contenteditable]').forEach(el=>el.removeAttribute('contenteditable'));}
async function toggleEditMode(){const on=document.body.classList.toggle('edit-mode');
  document.getElementById('editStatus').style.display=on?'inline-block':'none';
  document.getElementById('editBtn').textContent=on?'✓ Stop Editing':'✎ Edit';
  if(on){enableEditing();showToast('Edit mode — click text to edit, click a figure to replace');}
  else{await savePresentation();disableEditing();}}
let curFig=null;
document.addEventListener('click',e=>{if(!document.body.classList.contains('edit-mode'))return;
  const fc=e.target.closest('.figure-container');if(fc&&e.target.tagName==='IMG'){curFig=e.target;
    document.getElementById('imageUploadInput').click();}});
document.getElementById('imageUploadInput').addEventListener('change',e=>{const f=e.target.files[0];if(!f||!curFig)return;
  const r=new FileReader();r.onload=ev=>{curFig.src=ev.target.result;};r.readAsDataURL(f);});
async function savePresentation(){const clone=document.documentElement.cloneNode(true);
  clone.querySelectorAll('[contenteditable]').forEach(el=>el.removeAttribute('contenteditable'));
  clone.querySelectorAll('.edit-mode').forEach(el=>el.classList.remove('edit-mode'));
  const html='<!DOCTYPE html>\n'+clone.outerHTML;
  try{if(window.showSaveFilePicker){const h=await window.showSaveFilePicker({suggestedName:'presentation.html',
    types:[{description:'HTML',accept:{'text/html':['.html']}}]});const w=await h.createWritable();await w.write(html);await w.close();
    showToast('Saved');return;}}catch(err){if(err.name==='AbortError')return;}
  const b=new Blob([html],{type:'text/html'});const a=document.createElement('a');a.href=URL.createObjectURL(b);
  a.download='presentation.html';a.click();showToast('Downloaded edited copy');}
// ---- export PDF ----
async function downloadPDF(){if(typeof html2canvas==='undefined'||typeof window.jspdf==='undefined'){showToast('Libraries not loaded');return;}
  showToast('Generating PDF…',15000);document.querySelectorAll('.fade-in').forEach(el=>el.classList.add('visible'));
  const hide=document.querySelectorAll('.nav,.progress-bar,.kbd-hint,.download-btn,.edit-toolbar,.toast,.slide-counter,.source-text,.spot-btn');
  hide.forEach(el=>{el.dataset.od=el.style.display;el.style.display='none';});
  const {jsPDF}=window.jspdf;const pw=338,ph=190;const pdf=new jsPDF({orientation:'landscape',unit:'mm',format:[pw,ph]});
  for(let i=0;i<slides.length;i++){if(i>0)pdf.addPage([pw,ph],'landscape');const hs=slides[i];const o=hs.getAttribute('style')||'';
    hs.style.cssText='width:1280px;height:720px;min-height:720px;max-height:720px;overflow:hidden;scroll-snap-align:none;';
    try{const cv=await html2canvas(hs,{scale:2,useCORS:true,allowTaint:true,width:1280,height:720,windowWidth:1280,windowHeight:720,logging:false});
      pdf.addImage(cv.toDataURL('image/jpeg',0.92),'JPEG',0,0,pw,ph);}catch(err){console.warn(err);}hs.setAttribute('style',o);}
  hide.forEach(el=>{el.style.display=el.dataset.od||'';delete el.dataset.od;});pdf.save('presentation.pdf');showToast('PDF downloaded');}
// ---- export PPTX ----
async function downloadPPTX(){if(typeof PptxGenJS==='undefined'||typeof html2canvas==='undefined'){showToast('Libraries not loaded');return;}
  showToast('Generating PPTX…',15000);document.querySelectorAll('.fade-in').forEach(el=>el.classList.add('visible'));
  const hide=document.querySelectorAll('.nav,.progress-bar,.kbd-hint,.download-btn,.edit-toolbar,.toast,.slide-counter,.spot-btn');
  hide.forEach(el=>{el.dataset.od=el.style.display;el.style.display='none';});
  const pptx=new PptxGenJS();pptx.defineLayout({name:'WIDE',width:13.333,height:7.5});pptx.layout='WIDE';const N=slides.length;
  for(let i=0;i<N;i++){const hs=slides[i];const o=hs.getAttribute('style')||'';
    hs.style.cssText='width:1280px;height:720px;min-height:720px;max-height:720px;overflow:hidden;scroll-snap-align:none;';
    try{const cv=await html2canvas(hs,{scale:2,useCORS:true,allowTaint:true,width:1280,height:720,windowWidth:1280,windowHeight:720,logging:false});
      const ps=pptx.addSlide();ps.addImage({data:cv.toDataURL('image/png'),x:0,y:0,w:13.333,h:7.5});
      const dark=hs.classList.contains('title-slide')||hs.classList.contains('ending-slide');
      ps.addText((i+1)+' / '+N,{x:11.8,y:7.0,w:1.2,h:.35,fontSize:10,color:dark?'8AA4C8':'999999',align:'right'});}catch(err){console.warn(err);}
    hs.setAttribute('style',o);}
  hide.forEach(el=>{el.style.display=el.dataset.od||'';delete el.dataset.od;});await pptx.writeFile({fileName:'presentation.pptx'});showToast('PPTX downloaded');}
</script>
</body></html>'''

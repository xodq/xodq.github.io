# -*- coding: utf-8 -*-
"""Generates index.html and every project subpage from data.py.
Run:  python build.py     (no dependencies)
"""
import os, json, io
import sitedata as data

ROOT = os.path.dirname(os.path.abspath(__file__))
W = lambda p, s: io.open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='\n').write(s)

CSS_VARS = """
:root{
  --bg:#070707; --panel:#0b0b0b; --fg:#d6d6d6; --mute:#7d7d7d;
  --dim:#4a4a4a; --dimmer:#2b2b2b; --line:#151515;
  --hot:#5f8f4c; --hot-lo:#2f4a26; --hot-hi:#7cb463;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--bg);color:var(--fg)}
body{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;
  line-height:1.7;-webkit-font-smoothing:antialiased;font-size:13px}
a{color:inherit}
::-webkit-scrollbar{width:9px;height:9px}
::-webkit-scrollbar-track{background:#0b0b0b}
::-webkit-scrollbar-thumb{background:#1e1e1e;border:2px solid #0b0b0b}
::-webkit-scrollbar-thumb:hover{background:var(--hot-lo)}
"""

# ---------------------------------------------------------------- home page
HOME_CSS = CSS_VARS + """
body{height:100vh;overflow:hidden}
#bg{position:fixed;inset:0;z-index:0;background:#070707}
/* The source clips are small, several only 320px wide, so stretching them
   over the viewport turned them to mush. They sit centred at their own size
   instead, capped to the frame, which keeps them sharp and readable. */
#bg .m{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);
  width:auto;height:auto;max-width:min(72vw,1260px);max-height:90vh;
  object-fit:contain;opacity:0;transition:opacity .22s linear}
#bg .m.on{opacity:1}
#bg::after{content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse 62% 80% at 50% 50%,transparent 62%,#070707 100%)}
/* the two panels hug the edges and leave the middle clear for the video */
main{position:relative;z-index:1;height:100vh;display:grid;
  grid-template-columns:clamp(260px,25vw,340px) 1fr clamp(230px,22vw,300px);gap:0}
.gap{pointer-events:none}

/* ---- left: project stack ---- */
.left{display:flex;flex-direction:column;min-height:0;overflow-y:auto;
  overscroll-behavior:contain;padding:26px 0 16px 26px;border-right:1px solid var(--line);
  background:linear-gradient(90deg,rgba(7,7,7,.97),rgba(7,7,7,.8))}
.stack{flex:0 0 auto;border-top:1px solid var(--line);padding-right:12px}
.minor{padding-right:12px;margin-top:4px}
.row{display:block;text-decoration:none;border-bottom:1px solid var(--line);
  position:relative;overflow:hidden;transition:background .14s ease}
.row::before{content:'';position:absolute;left:0;top:0;bottom:0;width:2px;
  background:var(--hot);transform:scaleY(0);transform-origin:top;
  transition:transform .18s cubic-bezier(.16,1,.3,1)}
.row:hover::before,.row:focus-visible::before{transform:scaleY(1)}
.row:hover,.row:focus-visible{background:#0c0e0b;outline:none}
.row-head{display:block;padding:10px 12px}
.row-i{font-size:9px;color:var(--dimmer);margin-right:9px}
.row:hover .row-i{color:var(--hot)}
.row-t{font-size:14px;line-height:1.15;letter-spacing:-.2px;color:#b9b9b9}
.row:hover .row-t{color:#fff}
.row-g{display:block;font-size:8.5px;color:var(--dimmer);letter-spacing:1px;
  text-transform:uppercase;margin-top:2px;padding-left:23px}
.row:hover .row-g{color:var(--dim)}
.row-x{max-height:0;opacity:0;transition:max-height .24s cubic-bezier(.16,1,.3,1),opacity .16s ease}
.row:hover .row-x,.row:focus-visible .row-x{max-height:220px;opacity:1}
.row-xi{padding:0 12px 12px 35px;display:block}
.row-b{display:block;font-size:10px;color:var(--mute);line-height:1.6}
.row-o{display:inline-block;margin-top:7px;font-size:8.5px;letter-spacing:1.2px;
  color:var(--hot);border:1px solid var(--hot-lo);padding:3px 7px;white-space:nowrap}

/* ---- right: text column ---- */
.right{min-height:0;overflow-y:auto;padding:26px 22px 32px 20px;
  border-left:1px solid var(--line);
  background:linear-gradient(270deg,rgba(7,7,7,.97),rgba(7,7,7,.8))}
h1{font-size:12px;font-weight:400;letter-spacing:.6px}
h1 .s{color:var(--dimmer)}
.contact{margin-top:8px;font-size:11px;color:var(--mute);line-height:1.85}
.contact i{font-style:normal;color:var(--dimmer);display:inline-block;min-width:44px}
.contact b{color:var(--hot);font-weight:400}
/* lede sits folded away until hovered, so the column stays low profile */
.lede{margin-top:14px;font-size:11px;color:var(--dim);line-height:1.7;
  max-height:2.6em;overflow:hidden;cursor:default;
  transition:max-height .3s cubic-bezier(.16,1,.3,1),color .2s ease;
  -webkit-mask-image:linear-gradient(#000 55%,transparent);
  mask-image:linear-gradient(#000 55%,transparent)}
.lede:hover{max-height:22em;color:var(--mute);-webkit-mask-image:none;mask-image:none}
.edu{margin-top:11px;font-size:10.5px;color:var(--mute);
  border-left:2px solid var(--hot-lo);padding-left:8px}
.lbl{margin:22px 0 7px;font-size:8.5px;color:var(--dim);
  letter-spacing:1.8px;text-transform:uppercase}

/* cascading folders */
.fold{border-top:1px solid var(--line)}
.f{border-bottom:1px solid var(--line)}
.f>summary{list-style:none;cursor:pointer;padding:6px 3px;display:flex;
  gap:8px;align-items:baseline;font-size:10px;color:var(--dim);transition:.2s}
.f>summary::-webkit-details-marker{display:none}
.f-med{max-width:200px}
.f>summary:hover{color:#ccc;background:#0c0e0b}
.f .ar{color:var(--dimmer);font-size:7px;transition:transform .25s ease}
.f[open] .ar{transform:rotate(90deg);color:var(--hot)}
.f[open]>summary{color:#ccc}
.f-body{padding:2px 3px 11px 18px}
.f-sub{font-size:9.5px;color:var(--dimmer);line-height:1.6;margin-bottom:7px}
.f-med{position:relative;width:100%;max-width:230px;aspect-ratio:4/3;
  background:#000;border:1px solid var(--line);overflow:hidden}
.f-med img{width:100%;height:100%;object-fit:contain;opacity:.85;background:#000}
.f-sw{position:absolute;left:0;right:0;bottom:0;display:flex;gap:1px;background:rgba(0,0,0,.5)}
.f-sw button{flex:1;background:rgba(0,0,0,.45);border:0;cursor:pointer;font:inherit;
  font-size:9px;letter-spacing:.4px;color:#777;padding:4px 2px;transition:.18s}
.f-sw button.on{color:var(--hot-hi);background:rgba(95,143,76,.14)}
.f-sw button:hover{color:#ccc}

/* capabilities: one line each, the detail unfolds on hover */
.caps{border-top:1px solid var(--line)}
.cap{border-bottom:1px solid var(--line);padding:5px 3px;cursor:default;
  transition:background .2s ease}
.cap:hover{background:#0c0e0b}
.cap i{font-style:normal;display:block;font-size:9.5px;letter-spacing:1.2px;
  text-transform:uppercase;color:var(--dim);transition:color .2s ease}
.cap:hover i{color:var(--hot)}
.cap span{display:block;font-size:10.5px;color:var(--dimmer);line-height:1.5;
  max-height:0;opacity:0;overflow:hidden;
  transition:max-height .35s cubic-bezier(.16,1,.3,1),opacity .25s ease}
.cap:hover span{max-height:60px;opacity:1;margin-top:2px}

.note{margin-top:20px;padding:9px 10px;border:1px solid var(--line);
  background:var(--panel);font-size:9.5px;color:#505050;line-height:1.55}
.note b{color:var(--hot);font-weight:400;letter-spacing:1.2px;font-size:8.5px}
footer{margin-top:18px;font-size:9px;color:#242424}

/* the gate owns the screen in portrait, so nothing behind it should move.
   the stacked rules under it are the no-script fallback only. */
.port body{height:100vh;overflow:hidden}
.port main{grid-template-columns:1fr;height:auto}
.port .gap{display:none}
.port .left{padding:22px 16px 0;border-right:0;background:none}
.port .stack{overflow:visible;padding-right:0}
.port .right{overflow:visible;padding:22px 16px 32px;border-left:0;background:none}
.port .row-x{max-height:220px;opacity:1}
.port .row-xi{padding-left:12px}
.port .lede{max-height:none;-webkit-mask-image:none;mask-image:none;color:var(--mute)}
.port .cap span{max-height:60px;opacity:1;margin-top:2px}
.port #bg .m{max-width:94vw;max-height:58vh}
.port #bg .m.on{opacity:.38}
.port #idle{display:none}

/* a landscape phone is wide enough for the real three column layout, it is
   only short, so everything just gets tighter instead of stacking. */
@media(max-height:560px){
  main{grid-template-columns:clamp(180px,29vw,250px) 1fr clamp(160px,25vw,230px)}
  .left{padding:13px 0 10px 13px}
  .right{padding:13px 11px 18px 11px}
  .row-head{padding:6px 10px}
  .row-t{font-size:12px}
  .row-g{font-size:8px}
  .lbl{margin:12px 0 5px}
  .note{display:none}
  /* no hover on a phone, so the folded blocks have to be open already */
  .lede{max-height:none;-webkit-mask-image:none;mask-image:none;color:var(--mute);
    font-size:10.5px;line-height:1.6}
  .cap span{max-height:60px;opacity:1;margin-top:2px}
  #bg .m{max-width:min(58vw,900px);max-height:92vh}
  #idle{min-height:38px;padding-top:7px}
}

/* if someone forces it open on a browser that really is narrow, the three
   columns still have to fit rather than run off the side. */
@media(max-width:760px){
  main{grid-template-columns:minmax(140px,44vw) 1fr minmax(120px,34vw)}
  .left{padding:14px 0 10px 12px}
  .right{padding:14px 10px 18px 10px}
  .row-t{font-size:12px}
  .note{display:none}
}
main,.left,.right{min-width:0}

/* portrait phones get told to turn, because the whole thing is built wide */
#rot{display:none}
.port #rot{display:flex;position:fixed;inset:0;z-index:50;background:#070707;
  align-items:center;justify-content:center;text-align:center;padding:30px}
#rot .ph{display:block;width:52px;height:84px;margin:0 auto 30px;
  border:2px solid var(--hot);border-radius:8px;
  animation:turn 2.2s cubic-bezier(.65,0,.35,1) infinite}
#rot b{display:block;font-weight:400;font-size:14px;color:#d6d6d6;
  letter-spacing:1.8px;text-transform:uppercase}
#rot i{display:block;font-style:normal;font-size:11.5px;color:var(--dim);
  line-height:1.7;margin-top:12px;max-width:30ch}
/* the escape hatch has to be obvious: a few browsers report the wrong
   orientation, or none at all, and those people are stuck without it. */
#rot button{display:block;width:100%;max-width:280px;margin:34px auto 0;
  background:rgba(95,143,76,.1);border:1px solid var(--hot-lo);
  color:var(--hot-hi);font:inherit;font-size:12px;letter-spacing:1.6px;
  text-transform:uppercase;padding:15px 18px;cursor:pointer;
  -webkit-tap-highlight-color:transparent}
#rot button:active{background:rgba(95,143,76,.22)}
#rot small{display:block;font-size:9.5px;color:#3a3a3a;line-height:1.6;
  margin-top:12px;max-width:32ch;margin-left:auto;margin-right:auto}
@keyframes turn{0%,28%{transform:rotate(0)}
  62%,100%{transform:rotate(-90deg)}}

/* idle showcase caption, sits in the gutter under the stack so it never
   covers a row. reserves its height so the stack does not jump. */
#idle{flex:0 0 auto;min-height:50px;padding:11px 12px 0;pointer-events:none;
  border-top:1px solid var(--line);margin-top:10px;margin-right:12px;
  opacity:0;transform:translateY(6px);
  transition:opacity .25s ease,transform .25s cubic-bezier(.16,1,.3,1)}
#idle.on{opacity:1;transform:translateY(0)}
#idle i{font-style:normal;display:block;font-size:8px;letter-spacing:2px;
  text-transform:uppercase;color:var(--hot);margin-bottom:2px}
#idle b{font-weight:400;font-size:12px;color:#a8a8a8;letter-spacing:-.2px}
#idle span{display:block;font-size:9.5px;color:var(--dim);line-height:1.45;margin-top:1px}
"""

HOME_JS = """
const BG=document.getElementById('bg');
const cache={};
/* Only the visible clip is allowed to decode. Leaving the others playing
   behind opacity 0 pinned the CPU and made every hover stutter. */
function bgShow(src,rate){
  for(const k in cache){
    const el=cache[k];
    if(k===src) continue;
    el.classList.remove('on');
    if(el.pause) el.pause();
  }
  if(!src) return;
  let el=cache[src];
  if(!el){
    if(/\\.mp4$/.test(src)){
      el=document.createElement('video');
      el.muted=true; el.loop=true; el.playsInline=true;
      el.setAttribute('playsinline',''); el.preload='metadata'; el.src=src;
    }else{
      el=document.createElement('img'); el.src=src; el.alt='';
    }
    el.className='m'; cache[src]=el; BG.appendChild(el);
  }
  el.classList.add('on');
  if(el.play){
    el.playbackRate=rate||1;
    try{ el.currentTime=0; }catch(e){}
    el.play().catch(()=>{});
  }
}
/* Warm the clips up one at a time while the page is idle, so the first
   hover is not also a cold download. */
(function warm(){
  const rs=[...document.querySelectorAll('.row')];
  const srcs=rs.filter(r=>r.dataset.reel==='1').map(r=>r.dataset.bg)
    .concat(rs.filter(r=>r.dataset.reel!=='1').map(r=>r.dataset.bg));
  let i=0;
  const next=()=>{
    if(i>=srcs.length) return;
    const s=srcs[i++];
    if(/\.mp4$/.test(s)){
      const v=document.createElement('video');
      v.muted=true; v.preload='auto'; v.src=s;
      v.addEventListener('loadeddata',()=>{ v.remove(); schedule(); },{once:true});
      v.addEventListener('error',()=>{ v.remove(); schedule(); },{once:true});
      v.style.display='none'; document.body.appendChild(v);
    }else{ new Image().src=s; schedule(); }
  };
  const schedule=()=>('requestIdleCallback' in window)
    ? requestIdleCallback(next,{timeout:4000}) : setTimeout(next,900);
  addEventListener('load',()=>setTimeout(schedule,1200));
})();
/* idle: with nothing hovered, drift through the projects and name what each
   one is the best example of. any hover takes over, and it picks back up a
   few seconds after the pointer leaves. */
const IDLE=document.getElementById('idle');
const ALL=[...document.querySelectorAll('.row')];
/* the idle reel is a curated subset: only the footage worth looking at */
const ROWS=ALL.filter(r=>r.dataset.reel==='1')
  .sort((a,b)=>(+a.dataset.rank)-(+b.dataset.rank));
let idleAt=-1, idleT=null, resumeT=null, idling=false;
function idleStep(){
  idling=true;
  idleAt=(idleAt+1)%ROWS.length;
  const r=ROWS[idleAt];
  bgShow(r.dataset.bg,+r.dataset.rate);
  IDLE.classList.remove('on');
  setTimeout(()=>{
    if(!idling) return;
    IDLE.innerHTML='<i>'+r.dataset.t.toUpperCase()+
      '</i><b>'+r.dataset.show+'</b>';
    IDLE.classList.add('on');
  },170);
  idleT=setTimeout(idleStep,+r.dataset.dwell||2600);
}
function idleStop(){
  idling=false; clearTimeout(idleT); clearTimeout(resumeT);
  IDLE.classList.remove('on');
}
function idleLater(ms){
  clearTimeout(resumeT);
  resumeT=setTimeout(()=>{ idleAt=-1; idleStep(); },ms);
}
ALL.forEach(r=>{
  const s=r.dataset.bg;
  const over=()=>{ idleStop(); bgShow(s,+r.dataset.rate); };
  const out=()=>{ bgShow(null); idleLater(900); };
  r.addEventListener('mouseenter',over);
  r.addEventListener('focus',over);
  r.addEventListener('mouseleave',out);
  r.addEventListener('blur',out);
});
document.addEventListener('visibilitychange',()=>{
  if(document.hidden) idleStop(); else idleLater(200);
});
if(ROWS.length && !matchMedia('(prefers-reduced-motion: reduce)').matches)
  idleLater(120);
/* portrait gate: dismissible, and it clears itself once they turn the phone */
(function(){
  const R=document.getElementById('rot'); if(!R) return;
  R.querySelector('button').addEventListener('click',()=>{
    try{ sessionStorage.setItem('xrot','1'); }catch(e){}
    window.__xsync && window.__xsync();
  });
})();
/* folders: cycle their clips while open and on screen */
document.querySelectorAll('.f').forEach(f=>{
  const img=f.querySelector('.f-med img'); if(!img) return;
  const set=JSON.parse(f.dataset.set||'[]'); if(set.length<2) return;
  const btns=[...f.querySelectorAll('.f-sw button')];
  let cur=0,timer=null;
  const show=i=>{cur=i;img.src=set[i][0];btns.forEach((b,bi)=>b.classList.toggle('on',bi===i))};
  const queue=()=>{clearTimeout(timer);
    timer=setTimeout(()=>{show((cur+1)%set.length);queue()},set[cur][2]||3000)};
  btns.forEach((b,i)=>b.addEventListener('click',e=>{e.preventDefault();show(i);queue()}));
  f.addEventListener('toggle',()=>{ if(f.open) queue(); else clearTimeout(timer); });
});
"""

def head(title, desc, canon, extra_css="", rel=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
{extra_css}<style>{CSS_VARS}</style>
"""

def build_home():
    rows = []
    reel_rank = {pid: n for n, pid in enumerate(getattr(data, 'IDLE_REEL', []))}
    for i, p in enumerate(data.PROJECTS, 1):
        reel = ((' data-reel="1" data-rank="%d"' % reel_rank[p['id']])
                if p['id'] in reel_rank else '')
        dwell, rate = getattr(data, 'REEL_TIMING', {}).get(p['id'], (2600, 1))
        reel += ' data-dwell="%d" data-rate="%s"' % (dwell, rate)
        rows.append(
f"""      <a class="row" href="{p['id']}/" data-bg="{p['bg']}" data-i="{i:02d}"
         data-t="{p['title']}" data-show="{p.get('show','')}"{reel}>
        <div class="row-head"><span class="row-i">{i:02d}</span>
          <span class="row-t">{p['title']}</span>
          <span class="row-g">{p['tag']}</span></div>
        <div class="row-x"><div class="row-xi">
          <span class="row-b">{p['blurb']}</span>
          <span class="row-o">open &rarr;</span></div></div>
      </a>""")

    folders = []
    for a in data.ATW:
        js = json.dumps(a['imgs'])
        sw = ''
        if len(a['imgs']) > 1:
            sw = '<div class="f-sw">' + ''.join(
                f'<button class="{"on" if i==0 else ""}">{c}</button>'
                for i, (s, c, m) in enumerate(a['imgs'])) + '</div>'
        folders.append(
f"""      <details class="f" data-set='{js}'>
        <summary><span class="ar">&#9654;</span>{a['name']}</summary>
        <div class="f-body"><p class="f-sub">{a['sub']}</p>
          <div class="f-med"><img src="{a['imgs'][0][0]}" alt="" loading="lazy">{sw}</div>
        </div></details>""")

    caps = ''.join(f'<div class="cap"><i>{k}</i><span>{v}</span></div>'
                   for k, v in data.CAPABILITIES)
    contact = ''.join(
        f'<i>{k}</i>{"<b>"+v+"</b>" if hot else v}<br>' for k, v, hot in data.CONTACT)

    desc = ("Engineering portfolio: electric motorbike conversion with self-balancing "
            "robotics, VW/Audi ECU flashing and custom firmware, M82 shield sunglasses "
            "with tilted contra-rotating hinges, animatronic tail and metal fabrication.")
    html = head("xoddx", desc, data.SITE + "/") + f"""<style>{HOME_CSS}</style>
</head>
<body>
<script>
/* orientation straight from the viewport box. media queries and
   screen.orientation both come back wrong, or missing, on enough mobile
   browsers that the box is the only thing worth trusting. */
(function(){{
  var d=document.documentElement;
  function sync(){{
    var ok=false;
    try{{ ok=sessionStorage.getItem('xrot')==='1'; }}catch(e){{}}
    d.classList.toggle('port', !ok && innerWidth<=980 && innerHeight>innerWidth);
  }}
  window.__xsync=sync; sync();
  addEventListener('resize',sync);
  addEventListener('orientationchange',function(){{setTimeout(sync,120);}});
}})();
</script>
<div id="rot"><div>
  <span class="ph"></span>
  <b>rotate to landscape</b>
  <i>this one is built wide. turn the phone and the whole reel opens up.</i>
  <button>i already rotated</button>
  <small>some browsers report the wrong orientation. tap that and it opens anyway.</small>
</div></div>
<div id="bg"></div>
<main>
  <section class="left">
    <p class="lbl" style="margin:0 0 10px">projects</p>
    <div class="stack">
{chr(10).join(rows)}
    </div>
    <div id="idle"></div>
    <p class="lbl">minor</p>
    <div class="fold minor">
{chr(10).join(folders)}
    </div>
  </section>

  <div class="gap"></div>

  <section class="right">
    <p class="contact">{contact}</p>
    <p class="lede">{data.INTRO}</p>
    <p class="edu">{data.EDU}</p>

    <p class="lbl">capabilities</p>
    <div class="caps">{caps}</div>

    <div class="note"><b>STILL BUILDING</b><br>
      Ever growing. Projects get added as they get documented, and the ones already
      here are still moving.</div>
    <footer>&copy; xoddx</footer>
  </section>
</main>
<script>{HOME_JS}</script>
</body>
</html>
"""
    W('index.html', html)
    return len(html)

# ---------------------------------------------------------------- project pages
PROJ_CSS = """
body{max-width:980px;margin:0 auto;padding:34px 24px 80px}
.back{font-size:11px;color:var(--dim);text-decoration:none;display:inline-block;margin-bottom:26px}
.back:hover{color:var(--hot)}
h1{font-size:clamp(22px,4vw,34px);font-weight:400;letter-spacing:-1px;line-height:1.05}
.tag{font-size:10px;color:var(--dim);letter-spacing:1.4px;text-transform:uppercase;margin-top:8px}
.blurb{font-size:12px;color:var(--mute);line-height:1.8;max-width:62ch;margin-top:16px}
.links{display:flex;flex-wrap:wrap;gap:7px;margin-top:14px}
.links a{font-size:10px;letter-spacing:.5px;color:var(--dim);text-decoration:none;
  border:1px solid var(--line);padding:4px 9px;transition:.2s}
.links a:hover{border-color:var(--hot-lo);color:var(--hot)}
.flag{margin-top:16px;display:inline-block;font-size:10px;letter-spacing:1.6px;
  color:#b05a5a;border:1px solid #3a1f1f;background:#140808;padding:5px 10px}
.stage{margin-top:46px;border-top:1px solid var(--line);padding-top:20px}
.st-h{display:flex;align-items:baseline;gap:12px}
.st-n{font-size:10px;color:var(--hot)}
.st-t{font-size:16px;color:#e4e4e4}
.st-d{font-size:12px;color:var(--mute);line-height:1.8;max-width:66ch;margin-top:12px}
.st-d b{color:#cfcfcf;font-weight:400}
.shots{display:grid;gap:14px;margin-top:20px;
  grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.shot{border:1px solid var(--line);background:#050505}
.shot img,.shot video{width:100%;display:block;object-fit:contain;max-height:460px;background:#050505}
.shot.vid{max-width:420px;position:relative}
.shot.vid video{max-height:600px}
.unmute{position:absolute;top:9px;right:9px;z-index:2;cursor:pointer;
  font:inherit;font-size:9px;letter-spacing:1.2px;text-transform:uppercase;
  color:var(--hot);background:rgba(7,7,7,.8);border:1px solid var(--hot-lo);
  padding:4px 8px;transition:.2s}
.unmute:hover{color:#fff;border-color:var(--hot)}
.shot p{font-size:10.5px;color:var(--dimmer);padding:7px 9px;line-height:1.5}
footer{margin-top:60px;font-size:10px;color:#242424;border-top:1px solid var(--line);padding-top:16px}
"""

PROJ_JS = """
/* Clips autoplay looping. Browsers refuse autoplay with sound until the page
   has been interacted with, so each one starts muted with a tap-to-hear badge
   and the first click, key or scroll anywhere turns the sound on for good. */
(function(){
  const vids=[...document.querySelectorAll('.shot.vid video')];
  if(!vids.length) return;
  let on=false;
  vids.forEach(v=>{
    v.muted=true;
    v.play().catch(()=>{});
    const b=document.createElement('button');
    b.className='unmute'; b.type='button'; b.textContent='tap for sound';
    b.addEventListener('click',e=>{e.stopPropagation(); unmute();});
    v.parentNode.insertBefore(b,v.nextSibling);
    v.addEventListener('volumechange',()=>{
      b.style.display=(v.muted||!v.volume)?'':'none';
    });
  });
  function unmute(){
    if(on) return; on=true;
    vids.forEach(v=>{ v.muted=false; v.volume=1; v.play().catch(()=>{v.muted=true;}); });
  }
  ['pointerdown','keydown','touchstart','wheel'].forEach(ev=>
    document.addEventListener(ev,unmute,{once:true,passive:true}));
})();
"""


def build_projects():
    out = []
    for p in data.PROJECTS:
        stages = []
        for s in p['stages']:
            def media(src, cap):
                if src.endswith('.mp4'):
                    poster = src[:-4] + '.jpg'
                    pa = f' poster="../{poster}"' if os.path.exists(
                        os.path.join(ROOT, poster)) else ''
                    return (f'<figure class="shot vid"><video src="../{src}"{pa} controls '
                            f'autoplay loop muted playsinline preload="auto"'
                            f'></video><p>{cap}</p></figure>')
                return (f'<figure class="shot"><img src="../{src}" alt="" loading="lazy">'
                        f'<p>{cap}</p></figure>')
            shots = ''.join(media(src, cap) for src, cap in s['imgs'])
            stages.append(
f"""  <section class="stage">
    <div class="st-h"><span class="st-n">stage {s['n']}</span><span class="st-t">{s['name']}</span></div>
    <p class="st-d">{s['desc']}</p>
    <div class="shots">{shots}</div>
  </section>""")

        links = list(p.get('links', []))
        if p.get('scroll'):
            links = [('scroll the build &rarr;', 'scroll.html')] + links
        lk = ('<div class="links">' + ''.join(
            f'<a href="{u}"{" target=_blank rel=noopener" if u.startswith("http") else ""}>{l}</a>'
            for l, u in links) + '</div>') if links else ''
        flag = ('<div class="flag">NONFUNCTIONAL / DOES NOT FIRE / DEMONSTRATION ONLY</div>'
                if p.get('nonfunctional') else '')

        html = head(f"xoddx / {p['title']}", p['blurb'][:300],
                    f"{data.SITE}/{p['id']}/") + f"""<style>{PROJ_CSS}</style>
</head>
<body>
<a class="back" href="../">&larr; xoddx</a>
<h1>{p['title']}</h1>
<p class="tag">{p['tag']}</p>
<p class="blurb">{p['blurb']}</p>
{lk}{flag}
{chr(10).join(stages)}
<footer><a class="back" href="../" style="margin:0">&larr; xoddx</a> &nbsp; &copy; xoddx</footer>
<script>{PROJ_JS}</script>
</body>
</html>
"""
        d = os.path.join(ROOT, p['id'])
        os.path.isdir(d) or os.makedirs(d)
        W(os.path.join(p['id'], 'index.html'), html)
        out.append(p['id'])
    return out

if __name__ == '__main__':
    n = build_home()
    ids = build_projects()
    print('index.html %d bytes' % n)
    print('pages: ' + ', '.join('%s/' % i for i in ids))

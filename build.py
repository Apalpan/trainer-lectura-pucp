# -*- coding: utf-8 -*-
"""TrainerLectura PUCP — generador del single-file index.html (tema light)"""
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from data import E

assert [e["n"] for e in E] == list(range(1, 21)), "faltan ejercicios"
GRUPOS = ["Tesis y argumentos", "Inferencia y paráfrasis", "Refuerzo y refutación",
          "Tono y forma", "Aplicación"]
for e in E:
    assert e["grupo"] in GRUPOS and len(e["opts"]) == 4 and len(e["expl"]) == 4

DATA = json.dumps(E, ensure_ascii=False).replace("</", "<\\/")

CSS = r"""
:root{
  --bg:#f5f6fb; --s1:#ffffff; --s2:#eef0f8; --s3:#e3e7f4;
  --line:rgba(28,36,80,.10); --line2:rgba(28,36,80,.18);
  --ink:#171c33; --ink2:#454d70; --ink3:#7c83a6;
  --acc:#00805d; --accL:#00a876; --acc2:rgba(0,150,110,.10); --acc3:rgba(0,150,110,.30);
  --bad:#cf3453; --bad2:rgba(207,52,83,.10);
  --amber:#b26a00; --amber2:rgba(198,124,10,.12);
  --ease:cubic-bezier(.32,.72,0,1); --fast:150ms; --med:240ms;
  --sh:0 1px 2px rgba(23,28,51,.05), 0 8px 24px -12px rgba(23,28,51,.12);
}
@supports (color:oklch(0% 0 0)){
  :root{ --bg:oklch(.972 .008 275); --s2:oklch(.945 .012 275); --s3:oklch(.915 .016 275);
         --acc:oklch(.55 .12 165); }
}
*{box-sizing:border-box; margin:0}
html{scrollbar-gutter:stable; color-scheme:light}
body{
  background:var(--bg); color:var(--ink);
  font:400 16px/1.62 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-font-smoothing:antialiased; min-height:100dvh;
  background-image:radial-gradient(1000px 460px at 88% -12%, rgba(0,160,120,.07), transparent 60%),
                   radial-gradient(900px 420px at -8% 0%, rgba(90,110,240,.06), transparent 55%);
  background-attachment:fixed;
}
::selection{background:var(--acc3)}
h1,h2,h3{font-family:"Space Grotesk",Inter,system-ui,sans-serif; letter-spacing:-.015em; text-wrap:balance}
button{font:inherit; color:inherit; background:none; border:0; cursor:pointer}
:focus-visible{outline:none; box-shadow:0 0 0 2px var(--bg),0 0 0 4px var(--acc); border-radius:8px}
.num{font-variant-numeric:tabular-nums}

.top{position:sticky; top:0; z-index:40; backdrop-filter:blur(14px);
  background:color-mix(in srgb, var(--bg) 82%, transparent); border-bottom:1px solid var(--line)}
.top-in{max-width:1180px; margin:0 auto; padding:14px 22px; display:flex; align-items:center; gap:18px}
.brand{display:flex; flex-direction:column; gap:2px; min-width:0}
.brand b{font-family:"Space Grotesk"; font-size:1.06rem; white-space:nowrap}
.brand b i{color:var(--acc); font-style:normal}
.brand small{color:var(--ink3); font-size:.74rem; letter-spacing:.06em; text-transform:uppercase; white-space:nowrap}
.tstats{margin-left:auto; display:flex; align-items:center; gap:20px}
.tstat{display:flex; flex-direction:column; align-items:flex-end; line-height:1.25}
.tstat b{font-size:1.02rem; font-variant-numeric:tabular-nums}
.tstat span{font-size:.7rem; color:var(--ink3); text-transform:uppercase; letter-spacing:.08em}
.ring{width:46px; height:46px; flex:none}
.ring circle{fill:none; stroke-width:4}
.ring .bgc{stroke:var(--s3)}
.ring .fgc{stroke:var(--acc); stroke-linecap:round; transform:rotate(-90deg); transform-origin:center;
  transition:stroke-dashoffset .6s var(--ease)}
.ring text{fill:var(--ink); font-size:12.5px; font-weight:600}
.icob{width:38px; height:38px; border-radius:11px; display:grid; place-items:center;
  background:var(--s1); border:1px solid var(--line2); font-size:1rem;
  transition:transform var(--fast) var(--ease), background var(--fast) linear}
.icob:hover{background:var(--s2)} .icob:active{transform:scale(.94)}

.wrap{max-width:1180px; margin:0 auto; padding:30px 22px 90px}
.hero{display:flex; align-items:flex-end; justify-content:space-between; gap:24px; margin:14px 0 26px; flex-wrap:wrap}
.hero h1{font-size:clamp(1.5rem,3.4vw,2.2rem); line-height:1.14}
.hero p{color:var(--ink2); max-width:58ch; margin-top:8px; text-wrap:pretty}
.hero .cta{display:flex; gap:12px; flex-wrap:wrap}
.btn{display:inline-flex; align-items:center; gap:9px; padding:11px 20px; border-radius:12px;
  background:var(--s1); border:1px solid var(--line2); font-weight:600; font-size:.95rem;
  box-shadow:var(--sh); transition:transform var(--fast) var(--ease), background var(--fast) linear}
.btn:hover{background:var(--s2); transform:translateY(-1px)}
.btn:active{transform:scale(.97)}
.btn.pri{background:var(--acc); color:#fff; border-color:transparent}
.btn.pri:hover{background:var(--accL)}
.chips{display:flex; gap:8px; flex-wrap:wrap; margin:0 0 12px}
.chip{padding:7px 15px; border-radius:99px; border:1px solid var(--line2); color:var(--ink2);
  font-size:.86rem; font-weight:500; background:var(--s1); transition:all var(--fast) linear}
.chip:hover{color:var(--ink); border-color:var(--ink3)}
.chip[aria-pressed="true"]{background:var(--acc); border-color:var(--acc); color:#fff; font-weight:600}
.chip .ct{opacity:.7; font-size:.78em; margin-left:5px}
.subchips .chip{padding:5px 12px; font-size:.8rem}

.grid{display:grid; grid-template-columns:repeat(auto-fill,minmax(215px,1fr)); gap:12px; margin-top:18px}
.card{position:relative; text-align:left; background:var(--s1); border:1px solid var(--line);
  border-radius:14px; padding:15px 16px 13px; display:flex; flex-direction:column; gap:7px;
  box-shadow:var(--sh);
  transition:transform var(--fast) var(--ease), border-color var(--fast) linear}
.card:hover{transform:translateY(-2px); border-color:var(--acc3)}
.card:active{transform:scale(.98)}
.card .cn{font-family:"Space Grotesk"; font-size:1.35rem; font-weight:600; line-height:1}
.card .ctipo{font-size:.86rem; font-weight:600; color:var(--ink); line-height:1.3}
.card .cf{display:flex; align-items:center; gap:8px; margin-top:auto; flex-wrap:wrap}
.lvl{font-size:.68rem; letter-spacing:.04em; text-transform:uppercase; padding:2.5px 9px;
  border-radius:99px; border:1px solid var(--line2); color:var(--ink3)}
.lvl.facil{color:var(--acc); border-color:var(--acc3)}
.lvl.medio{color:var(--amber); border-color:rgba(178,106,0,.35)}
.lvl.dificil{color:var(--bad); border-color:rgba(207,52,83,.35)}
.card .tt{font-size:.72rem; color:var(--ink3); font-variant-numeric:tabular-nums}
.card .st{margin-left:auto; width:20px; height:20px; border-radius:99px; display:grid; place-items:center;
  font-size:.72rem; font-weight:800; color:#fff}
.card .st.ok{background:var(--acc)} .card .st.bad{background:var(--bad)}
.card .st.pend{background:none; border:1.5px dashed var(--line2)}
.empty{grid-column:1/-1; text-align:center; color:var(--ink3); padding:70px 0; border:1px dashed var(--line2); border-radius:14px}

.tipostats{margin-top:34px; background:var(--s1); border:1px solid var(--line); border-radius:16px;
  padding:20px 24px; box-shadow:var(--sh)}
.tipostats h3{font-size:.98rem; margin-bottom:12px}
.tline{display:flex; align-items:center; gap:12px; padding:5px 0; font-size:.88rem}
.tline .tn{flex:1; color:var(--ink2)}
.tline .tbar{flex:2; height:7px; border-radius:99px; background:var(--s3); overflow:hidden}
.tline .tbar i{display:block; height:100%; border-radius:99px; background:var(--acc)}
.tline .tv{width:56px; text-align:right; color:var(--ink3); font-variant-numeric:tabular-nums; font-size:.8rem}

/* overlay */
.ov{position:fixed; inset:0; z-index:60; display:none; overflow-y:auto; overscroll-behavior:contain;
  background:color-mix(in srgb, var(--bg) 55%, white)}
.ov.on{display:block}
.ov-in{max-width:860px; margin:0 auto; padding:26px 22px 120px}
@media (prefers-reduced-motion:no-preference){
  .ov.on .panel{animation:up var(--med) var(--ease)}
  @keyframes up{from{opacity:0; transform:translateY(14px)}}
}
.ovbar{display:flex; align-items:center; gap:10px; margin-bottom:16px; position:sticky; top:0;
  padding:10px 0; background:color-mix(in srgb, var(--bg) 75%, white); z-index:5}
.ovbar .pos{color:var(--ink3); font-size:.86rem}
.ovbar .sp{flex:1}
.cdown{display:inline-flex; align-items:center; gap:8px; font-variant-numeric:tabular-nums;
  font-weight:700; font-size:1rem; padding:7px 16px; border-radius:99px;
  background:var(--acc2); color:var(--acc); border:1px solid var(--acc3)}
.cdown.warn{background:var(--amber2); color:var(--amber); border-color:rgba(178,106,0,.35)}
.cdown.over{background:var(--bad2); color:var(--bad); border-color:rgba(207,52,83,.35)}
.cdown small{font-weight:500; font-size:.72rem; opacity:.85}
.panel{background:var(--s1); border:1px solid var(--line); border-radius:20px;
  padding:clamp(20px,4vw,34px); box-shadow:var(--sh)}
.phead{display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:16px}
.pnum{font-family:"Space Grotesk"; font-weight:700; font-size:1rem; color:var(--acc);
  background:var(--acc2); border:1px solid var(--acc3); padding:4px 13px; border-radius:99px}
.ptag{font-size:.8rem; color:var(--ink2); border:1px solid var(--line2); padding:4px 12px; border-radius:99px; background:var(--s2)}
.texto{font-size:1.04rem; line-height:1.85; text-wrap:pretty; padding:18px 22px;
  background:var(--s2); border-radius:14px; border:1px solid var(--line)}
.preg{font-weight:650; font-size:1.05rem; margin:20px 2px 4px; text-wrap:balance}
.opts{display:flex; flex-direction:column; gap:10px; margin:16px 0 8px}
.opt{display:flex; align-items:flex-start; gap:13px; text-align:left; padding:13px 16px;
  background:var(--s1); border:1.5px solid var(--line2); border-radius:13px; font-size:.97rem;
  line-height:1.55;
  transition:transform var(--fast) var(--ease), border-color var(--fast) linear, background var(--fast) linear}
.opt:hover{border-color:var(--acc3); transform:translateY(-1px)}
.opt:active{transform:scale(.99)}
.opt .L{flex:none; width:28px; height:28px; border-radius:9px; display:grid; place-items:center;
  background:var(--s3); font-weight:700; font-size:.82rem; margin-top:1px}
.opt.sel-ok{border-color:var(--acc); background:var(--acc2)}
.opt.sel-ok .L{background:var(--acc); color:#fff}
.opt.sel-bad{border-color:var(--bad); background:var(--bad2)}
.opt.sel-bad .L{background:var(--bad); color:#fff}
.opt.reveal{border-color:var(--acc)}
.opt.reveal .L{box-shadow:inset 0 0 0 2px var(--acc)}
.opt:disabled{cursor:default}
.opt:disabled:hover{transform:none}

.fb{display:none; margin-top:22px; border-top:1px solid var(--line); padding-top:20px}
.fb.on{display:block}
@media (prefers-reduced-motion:no-preference){
  .fb.on{transition:opacity var(--med) var(--ease), transform var(--med) var(--ease)}
  @starting-style{.fb.on{opacity:0; transform:translateY(10px)}}
}
.verdict{display:flex; align-items:center; gap:12px; font-weight:650; font-size:1.02rem; flex-wrap:wrap}
.verdict.good{color:var(--acc)} .verdict.bad{color:var(--bad)}
.tchip{font-size:.8rem; font-weight:600; padding:4px 12px; border-radius:99px}
.tchip.ok{background:var(--acc2); color:var(--acc)}
.tchip.slow{background:var(--amber2); color:var(--amber)}
.fbsec{margin-top:16px}
.fbsec h4{font-size:.76rem; letter-spacing:.09em; text-transform:uppercase; color:var(--ink3); margin-bottom:7px}
.fbsec .why{background:var(--acc2); border:1px solid var(--acc3); border-radius:12px; padding:13px 17px; font-size:.94rem}
.desc{display:flex; gap:11px; padding:9px 4px; font-size:.9rem; color:var(--ink2); border-bottom:1px dashed var(--line)}
.desc:last-child{border:0}
.desc .dl{flex:none; width:22px; height:22px; border-radius:7px; display:grid; place-items:center;
  background:var(--s3); color:var(--ink3); font-weight:700; font-size:.72rem; margin-top:2px}
.desc.k .dl{background:var(--acc); color:#fff}
.trampa{background:var(--bad2); border:1px solid rgba(207,52,83,.25); border-radius:12px;
  padding:12px 17px; font-size:.92rem}
.trampa b{color:var(--bad)}
.regla{background:var(--s2); border-left:3px solid var(--acc); border-radius:10px;
  padding:12px 17px; font-size:.94rem; font-weight:500}
.pnav{display:flex; gap:11px; margin-top:26px}
.pnav .btn{flex:1; justify-content:center}

dialog{border:0; border-radius:20px; background:var(--s1); color:var(--ink); padding:0;
  max-width:460px; width:calc(100vw - 40px); box-shadow:0 30px 80px rgba(23,28,51,.25)}
dialog::backdrop{background:rgba(23,28,51,.35); backdrop-filter:blur(4px)}
.dlg{padding:28px}
.dlg h3{margin-bottom:6px}
.dlg p{color:var(--ink2); font-size:.92rem; margin-bottom:18px}
.dlg .row{display:flex; gap:8px; flex-wrap:wrap; margin:8px 0 18px}
.dlg label{display:block; font-size:.78rem; color:var(--ink3); text-transform:uppercase; letter-spacing:.07em; margin-bottom:7px}
.bigscore{font-family:"Space Grotesk"; font-size:2.6rem; font-weight:700; line-height:1;
  color:var(--acc); margin:10px 0 2px}
.sumline{display:flex; align-items:center; gap:10px; padding:8px 4px; border-bottom:1px solid var(--line); font-size:.9rem}
.sumline:last-child{border:0}
.sumline .sn{width:34px; color:var(--ink3)}
.sumline .stipo{flex:1; color:var(--ink2)}
.sumline .si{font-weight:700}
.sumline .si.ok{color:var(--acc)} .sumline .si.bad{color:var(--bad)}
.sumlist{max-height:320px; overflow-y:auto; margin-top:14px}

footer{margin-top:60px; text-align:center; color:var(--ink3); font-size:.82rem}
footer b{color:var(--ink2)}
@media (max-width:720px){
  .tstats{gap:12px} .tstat span{display:none}
  .top-in{padding:12px 16px} .wrap{padding:22px 16px 80px}
  .grid{grid-template-columns:1fr 1fr; gap:9px}
  .texto{font-size:.98rem; padding:14px 16px}
}
@media (max-width:460px){ .grid{grid-template-columns:1fr} }
@media (prefers-reduced-motion:reduce){ *{transition:none !important; animation:none !important} }
"""

JS = r"""
const E = __DATA__;
const GRUPOS = __GRUPOS__;
const LS = 'tl_pucp_v1';
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
let st = {ans:{}};
try{ st = Object.assign(st, JSON.parse(localStorage.getItem(LS)||'{}')); }catch(e){}
if(!st.ans || typeof st.ans!=='object') st.ans={};
const save = () => localStorage.setItem(LS, JSON.stringify(st));

let fGrupo='Todos', fEstado='Todos';
let order = E.map(e=>e.n);
let cur = null, t0 = 0, cdId = null;
let ronda = null; // {list, i, t0, res:[]}

function stats(){
  const ns = Object.keys(st.ans);
  const ok = ns.filter(n=>st.ans[n].ok).length;
  return {tot:E.length, done:ns.length, ok, acc: ns.length? Math.round(ok/ns.length*100):0};
}
function paintStats(){
  const s = stats();
  $('#stDone').textContent = s.done+'/'+s.tot;
  $('#stOk').textContent = s.ok;
  $('#stAcc').textContent = s.acc+'%';
  const C = 2*Math.PI*19;
  $('#ringFg').style.strokeDasharray = C;
  $('#ringFg').style.strokeDashoffset = C*(1 - s.done/s.tot);
  $('#ringTx').textContent = Math.round(s.done/s.tot*100)+'%';
  $('#ctaGo').textContent = s.done ? 'Continuar' : 'Empezar el ejercicio 1';
  paintTipos();
}
function paintTipos(){
  const by = {};
  E.forEach(e=>{
    const a = st.ans[e.n];
    if(!by[e.tipo]) by[e.tipo] = {n:0, ok:0};
    if(a){ by[e.tipo].n++; if(a.ok) by[e.tipo].ok++; }
  });
  const rows = Object.entries(by).filter(([,v])=>v.n>0);
  $('#tipostats').style.display = rows.length? '':'none';
  $('#tipolines').innerHTML = rows.map(([t,v])=>{
    const p = Math.round(v.ok/v.n*100);
    return `<div class="tline"><span class="tn">${t}</span>
      <span class="tbar"><i style="width:${p}%"></i></span>
      <span class="tv num">${v.ok}/${v.n}</span></div>`;
  }).join('');
}
function match(e){
  if(fGrupo!=='Todos' && e.grupo!==fGrupo) return false;
  const a = st.ans[e.n];
  if(fEstado==='Pendientes') return !a;
  if(fEstado==='Correctos') return a && a.ok;
  if(fEstado==='Fallados') return a && !a.ok;
  return true;
}
function paintChips(){
  const cnt = g => E.filter(e=>g==='Todos'||e.grupo===g).length;
  $('#chips').innerHTML = ['Todos',...GRUPOS].map(g=>
    `<button class="chip" aria-pressed="${g===fGrupo}" data-g="${g}">${g}<span class="ct num">${cnt(g)}</span></button>`).join('');
  $$('#chips .chip').forEach(c=>c.onclick=()=>{fGrupo=c.dataset.g; paintChips(); paintGrid();});
  const est=['Todos','Pendientes','Correctos','Fallados'];
  $('#subchips').innerHTML = est.map(x=>
    `<button class="chip" aria-pressed="${x===fEstado}" data-e="${x}">${x}</button>`).join('');
  $$('#subchips .chip').forEach(c=>c.onclick=()=>{fEstado=c.dataset.e; paintChips(); paintGrid();});
}
function lvlClass(n){ return n==='fácil'?'facil':(n==='medio'?'medio':'dificil'); }
function paintGrid(){
  const list = E.filter(match);
  order = list.map(e=>e.n);
  $('#grid').innerHTML = list.length ? list.map(e=>{
    const a = st.ans[e.n];
    const stc = a ? (a.ok?'ok':'bad') : 'pend';
    const sts = a ? (a.ok?'&#10003;':'&#10007;') : '';
    return `<button class="card" data-n="${e.n}" aria-label="Ejercicio ${e.n}: ${e.tipo}">
      <span class="cn num">${String(e.n).padStart(2,'0')}</span>
      <span class="ctipo">${e.tipo}</span>
      <span class="cf"><span class="lvl ${lvlClass(e.nivel)}">${e.nivel}</span>
      <span class="tt num">&#9201; ${e.t} s</span><span class="st ${stc}">${sts}</span></span></button>`;
  }).join('') : `<div class="empty">No hay ejercicios con este filtro.</div>`;
  $$('#grid .card').forEach(c=>c.onclick=()=>open(+c.dataset.n));
}

/* cronómetro regresivo */
function fmt(s){
  const neg = s<0; s = Math.abs(s);
  return (neg?'+':'')+String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
}
function tickCd(){
  if(!cur) return;
  const left = cur.t - Math.floor((Date.now()-t0)/1000);
  const el = $('#cdown');
  el.querySelector('b').textContent = fmt(left);
  el.className = 'cdown' + (left<0?' over':(left<=cur.t*0.25?' warn':''));
}
function stopCd(){ if(cdId){ clearInterval(cdId); cdId=null; } }

function open(n, fromHash){
  cur = E.find(e=>e.n===n);
  if(!fromHash && !ronda) history.replaceState(null,'','#e/'+n);
  const inR = !!ronda;
  const a = st.ans[n];
  const oi = order.indexOf(n);
  $('#ovPos').textContent = inR ? `Ejercicio ${ronda.i+1} / ${ronda.list.length}`
    : (oi>=0 ? `${oi+1} / ${order.length} en este filtro` : `Ejercicio ${n}`);
  $('#pHead').innerHTML = `<span class="pnum">E${n}</span><span class="ptag">${cur.tipo}</span>
    <span class="lvl ${lvlClass(cur.nivel)}">${cur.nivel}</span>`;
  $('#pTexto').innerHTML = cur.texto;
  $('#pPreg').textContent = cur.preg;
  const L='ABCD';
  $('#pOpts').innerHTML = cur.opts.map((o,i)=>
    `<button class="opt" data-i="${i}"><span class="L">${L[i]}</span><span>${o}</span></button>`).join('');
  $$('#pOpts .opt').forEach(b=>b.onclick=()=>pick(+b.dataset.i));
  $('#fb').className='fb';
  const noNav = inR || oi<0;
  $('#ovPrev').style.display = noNav?'none':'';
  $('#ovNext').style.display = noNav?'none':'';
  $('#pnavRow').style.display = noNav?'none':'';
  $('#ov').classList.add('on');
  document.body.style.overflow='hidden';
  $('#ov').scrollTop = 0;
  stopCd();
  if(a && !inR && Number.isInteger(a.pick)){
    $('#cdown').style.visibility='hidden';
    showPick(a.pick, a.secs);
  } else {
    $('#cdown').style.visibility='';
    t0 = Date.now(); tickCd(); cdId = setInterval(tickCd, 250);
  }
}
function close(){
  stopCd();
  $('#ov').classList.remove('on');
  document.body.style.overflow='';
  if(!ronda) history.replaceState(null,'','#');
  cur=null; paintGrid(); paintStats();
}
function showPick(i, secs){
  stopCd();
  const bs = $$('#pOpts .opt');
  if(!bs[i]) return;
  bs.forEach(b=>b.disabled=true);
  const good = i===cur.ans;
  bs[i].classList.add(good?'sel-ok':'sel-bad');
  if(!good) bs[cur.ans].classList.add('reveal');
  if(ronda) return;                       // en ronda: sin feedback hasta el final
  const L='ABCD';
  const inTime = secs<=cur.t;
  $('#fbVerdict').className = 'verdict '+(good?'good':'bad');
  $('#fbVerdict').innerHTML = (good? '&#10003; ¡Correcta!' : `&#10007; Marcaste ${L[i]} · la clave es ${L[cur.ans]}`)
    + ` <span class="tchip ${inTime?'ok':'slow'}">&#9201; ${secs} s / objetivo ${cur.t} s${inTime?'':' — pasaste el tiempo'}</span>`;
  $('#fbWhy').innerHTML = cur.expl[cur.ans];
  $('#fbDesc').innerHTML = cur.opts.map((o,j)=>{
    if(j===cur.ans) return '';
    return `<div class="desc"><span class="dl">${L[j]}</span><span>${cur.expl[j]}</span></div>`;
  }).join('');
  $('#fbTrampa').innerHTML = '<b>Trampa:</b> '+cur.trampa;
  $('#fbRegla').innerHTML = '&#9889; '+cur.regla;
  $('#fb').className='fb on';
}
function pick(i){
  if(!cur) return;
  const secs = Math.max(1, Math.round((Date.now()-t0)/1000));
  if(!st.ans[cur.n]){ st.ans[cur.n] = {pick:i, ok:i===cur.ans, secs}; save(); paintStats(); }
  if(ronda){
    ronda.res.push({n:cur.n, ok:i===cur.ans, pick:i, secs});
    showPick(i, secs);
    setTimeout(nextRonda, i===cur.ans? 500: 900);
  } else showPick(i, secs);
}
function nav(d){
  if(!cur||ronda) return;
  const i = order.indexOf(cur.n);
  if(i<0) return;
  const j=i+d;
  if(j<0||j>=order.length) return;
  open(order[j]);
}

/* ronda completa */
function startRonda(){
  $('#dlgRonda').close();
  ronda = {list:E.map(e=>e.n), i:0, t0:Date.now(), res:[]};
  open(ronda.list[0]);
}
function nextRonda(){
  if(!ronda) return;
  ronda.i++;
  if(ronda.i < ronda.list.length){ open(ronda.list[ronda.i]); return; }
  const secs = Math.floor((Date.now()-ronda.t0)/1000);
  const ok = ronda.res.filter(r=>r.ok).length;
  $('#sumScore').textContent = ok+' / '+ronda.res.length;
  $('#sumTime').textContent = 'Tiempo total: '+fmt(secs)+' · '+Math.round(secs/ronda.res.length)+' s por ejercicio';
  const L='ABCD';
  $('#sumList').innerHTML = ronda.res.map(r=>{
    const e=E.find(x=>x.n===r.n);
    return `<div class="sumline"><span class="sn num">E${r.n}</span><span class="stipo">${e.tipo}</span>
      <span class="num" style="color:var(--ink3);font-size:.8rem">${L[r.pick]}&rarr;${L[e.ans]} · ${r.secs}s</span>
      <button class="chip" data-n="${r.n}" style="padding:3px 10px;font-size:.75rem">corregir</button>
      <span class="si ${r.ok?'ok':'bad'}">${r.ok?'&#10003;':'&#10007;'}</span></div>`;
  }).join('');
  ronda=null; close();
  $('#dlgSum').showModal();
  $$('#sumList .chip').forEach(b=>b.onclick=()=>{ $('#dlgSum').close(); open(+b.dataset.n); });
}

document.addEventListener('keydown', e=>{
  if($('#dlgRonda').open || $('#dlgSum').open) return;
  if(!cur) return;
  if(e.ctrlKey || e.metaKey || e.altKey) return;
  if(e.key==='Escape'){ if(!ronda) close(); return; }
  if(e.key==='ArrowRight'){ nav(1); return; }
  if(e.key==='ArrowLeft'){ nav(-1); return; }
  const k = e.key.toUpperCase();
  const idx = 'ABCD'.indexOf(k)>=0 ? 'ABCD'.indexOf(k) : ('1234'.indexOf(e.key)>=0?'1234'.indexOf(e.key):-1);
  if(idx>=0 && !$('#pOpts .opt:disabled')) pick(idx);
});
$('#ovClose').onclick = ()=>{ if(ronda){ if(confirm('¿Abandonar la ronda completa?')){ ronda=null; close(); } } else close(); };
$('#ovPrev').onclick = ()=>nav(-1);
$('#ovNext').onclick = ()=>nav(1);
$('#ctaGo').onclick = ()=>{ const p = E.find(e=>!st.ans[e.n]); open(p?p.n:1); };
$('#ctaRonda').onclick = ()=>$('#dlgRonda').showModal();
$('#rondaGo').onclick = startRonda;
$('#rondaCancel').onclick = ()=>$('#dlgRonda').close();
$('#sumClose').onclick = ()=>$('#dlgSum').close();
$('#stReset').onclick = ()=>{ if(confirm('¿Borrar todo tu progreso?')){ st={ans:{}}; save(); paintStats(); paintGrid(); } };

paintChips(); paintGrid(); paintStats();
const m = location.hash.match(/^#e\/(\d+)$/);
if(m){ const n=+m[1]; if(n>=1&&n<=20) open(n,true); }
"""

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TrainerLectura · PUCP — 20 ejercicios de velocidad y precisión</title>
<meta name="description" content="Entrenador de Lectura PUCP / Evaluación del Talento: 20 microtextos originales con cronómetro, corrección razonada, trampas típicas y reglas rápidas.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400..750;1,400..600&family=Space+Grotesk:wght@500..700&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#128214;</text></svg>">
<style>__CSS__</style>
</head>
<body>

<header class="top">
  <div class="top-in">
    <div class="brand">
      <b>Trainer<i>Lectura</i> · PUCP</b>
      <small>Evaluación del Talento · velocidad y precisión</small>
    </div>
    <div class="tstats">
      <div class="tstat"><b id="stDone" class="num">0/20</b><span>respondidos</span></div>
      <div class="tstat"><b id="stOk" class="num">0</b><span>aciertos</span></div>
      <div class="tstat"><b id="stAcc" class="num">0%</b><span>precisión</span></div>
      <svg class="ring" viewBox="0 0 46 46" aria-label="progreso">
        <circle class="bgc" cx="23" cy="23" r="19"/>
        <circle class="fgc" id="ringFg" cx="23" cy="23" r="19"/>
        <text id="ringTx" x="23" y="27.5" text-anchor="middle">0%</text>
      </svg>
      <button class="icob" id="stReset" title="Reiniciar progreso" aria-label="Reiniciar progreso">&#8635;</button>
    </div>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div>
      <h1>Lee. Marca. Corrige.<br>Contra el reloj.</h1>
      <p>20 microtextos originales tipo examen PUCP que cubren los 14 patrones de pregunta:
      tesis, inferencia, paráfrasis, refutación, tono, diálogos, imagen y más. Cada ejercicio tiene
      tiempo objetivo — y una corrección que te enseña la trampa y la regla para no volver a caer.</p>
    </div>
    <div class="cta">
      <button class="btn pri" id="ctaGo">Empezar</button>
      <button class="btn" id="ctaRonda">&#9201; Ronda completa (20)</button>
    </div>
  </section>

  <div class="chips" id="chips"></div>
  <div class="chips subchips" id="subchips"></div>
  <div class="grid" id="grid"></div>

  <section class="tipostats" id="tipostats" style="display:none">
    <h3>Precisión por tipo de pregunta</h3>
    <div id="tipolines"></div>
  </section>

  <footer><b>TrainerLectura</b> · microtextos y correcciones originales — entrenamiento personal, uso educativo</footer>
</main>

<div class="ov" id="ov" role="dialog" aria-modal="true" aria-label="Ejercicio">
  <div class="ov-in">
    <div class="ovbar">
      <button class="icob" id="ovClose" aria-label="Cerrar">&#10005;</button>
      <span class="pos" id="ovPos"></span>
      <span class="sp"></span>
      <span class="cdown" id="cdown"><small>objetivo</small><b class="num">00:45</b></span>
      <button class="icob" id="ovPrev" aria-label="Anterior">&#8592;</button>
      <button class="icob" id="ovNext" aria-label="Siguiente">&#8594;</button>
    </div>
    <div class="panel">
      <div class="phead" id="pHead"></div>
      <div class="texto" id="pTexto"></div>
      <div class="preg" id="pPreg"></div>
      <div class="opts" id="pOpts"></div>
      <div class="fb" id="fb">
        <div class="verdict" id="fbVerdict"></div>
        <div class="fbsec"><h4>Por qué es la clave</h4><div class="why" id="fbWhy"></div></div>
        <div class="fbsec"><h4>Por qué se descartan</h4><div id="fbDesc"></div></div>
        <div class="fbsec"><div class="trampa" id="fbTrampa"></div></div>
        <div class="fbsec"><h4>Regla rápida</h4><div class="regla" id="fbRegla"></div></div>
      </div>
      <div class="pnav" id="pnavRow">
        <button class="btn" onclick="nav(-1)">&#8592; Anterior</button>
        <button class="btn" onclick="nav(1)">Siguiente &#8594;</button>
      </div>
    </div>
  </div>
</div>

<dialog id="dlgRonda">
  <div class="dlg">
    <h3>&#9201; Ronda completa</h3>
    <p>Los 20 ejercicios seguidos, en orden, con cronómetro corriendo. Sin correcciones hasta
    el final: al terminar verás tu hoja de claves, tu tiempo por ejercicio y podrás corregir uno por uno.</p>
    <div class="row"><button class="btn pri" id="rondaGo">Comenzar</button>
    <button class="btn" id="rondaCancel">Cancelar</button></div>
  </div>
</dialog>

<dialog id="dlgSum">
  <div class="dlg">
    <h3>Hoja de resultados</h3>
    <div class="bigscore num" id="sumScore">0/0</div>
    <p id="sumTime"></p>
    <div class="sumlist" id="sumList"></div>
    <div class="row" style="margin-top:16px"><button class="btn pri" id="sumClose">Cerrar</button></div>
  </div>
</dialog>

<script>__JS__</script>
</body>
</html>
"""

html = (HTML.replace("__CSS__", CSS)
            .replace("__JS__", JS.replace("__DATA__", DATA).replace("__GRUPOS__", json.dumps(GRUPOS, ensure_ascii=False))))
out = r"d:\AP\trainer-lectura-pucp\index.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"OK -> {out}  ({len(html)/1024:.0f} KB, {len(E)} ejercicios)")

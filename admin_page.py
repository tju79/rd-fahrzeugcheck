from pages import COMMON_JS, HEAD

EXTRA_CSS = """
<style>
.cfg{display:grid;grid-template-columns:230px 1fr;gap:18px;align-items:start}
.snav{position:sticky;top:8px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px}
.snav .grp{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);font-weight:700;padding:12px 10px 4px}
.snav .grp:first-child{padding-top:4px}
.snav a{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:9px 10px;border-radius:8px;color:var(--ink);text-decoration:none;font-weight:600;font-size:16px;cursor:pointer}
.snav a:hover{background:#f1f3f6}
.snav a.act{background:var(--red);color:#fff}
.snav a .n{font-size:12px;font-weight:700;opacity:.75}
.snav a .n{margin-left:auto}.snav kbd.key{font:600 11px ui-monospace,monospace;border:1px solid var(--line);border-radius:4px;padding:0 5px;color:var(--mut);background:#fff;min-width:16px;text-align:center}.snav a.act kbd.key{color:var(--ink)}
@media(max-width:1000px),(pointer:coarse){.snav kbd.key{display:none}}
.crumb{color:var(--mut);font-size:14px;margin:0 0 6px}
@media(max-width:1000px){.cfg{grid-template-columns:1fr}.snav{position:static;display:flex;flex-wrap:wrap;gap:4px;align-items:center}.snav .grp{padding:4px 8px 4px 4px}.snav a{padding:7px 12px;border:1px solid var(--line)}}
.atabs{display:flex;gap:6px;border-bottom:2px solid var(--line);margin:8px 0 14px;flex-wrap:wrap}
.atab{padding:10px 18px;cursor:pointer;font-weight:700;border-radius:10px 10px 0 0;color:var(--mut)}
.atab.act{background:#fff;color:var(--red);border:1px solid var(--line);border-bottom:2px solid #fff;margin-bottom:-2px}
.split{display:grid;grid-template-columns:minmax(340px,4fr) minmax(520px,7fr);gap:14px;align-items:start}
.pane{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}
.list{max-height:68vh;overflow:auto;margin-top:8px;border-top:1px solid var(--line)}
.li{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;padding:9px 8px;border-bottom:1px solid var(--line);cursor:pointer}
.li:hover{background:#f4f6f9}.li.sel{background:#dbe8fd;box-shadow:inset 7px 0 0 var(--blue);font-weight:700;outline:2px solid #9dbbf0;outline-offset:-2px}
.li .n{flex:1 1 170px;font-weight:600}.li .m{font-size:13px;color:var(--mut);white-space:nowrap}
.lrow{display:flex;gap:8px;align-items:center;padding:5px 0;border-top:1px solid var(--line)}.lrow:first-of-type{border-top:0}.lrow input,.lrow select{margin:0}.lrow .grow{flex:1;min-width:140px}.lrow .num{min-width:84px;text-align:right}.lrow button.small{min-height:40px}
.chipbar{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}
.chip{padding:5px 12px;border:1px solid var(--line);border-radius:999px;cursor:pointer;font-size:14px;background:#fff;font-weight:600}
.chip.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.chip.all.on{background:var(--ok);border-color:var(--ok)}
.b-all{background:var(--ok);color:#fff}.b-part{background:#e3e8ef;color:#2b3440}.b-med{background:#e8e0f7;color:#4a2d8a}.b-hyg{background:#dff3f7;color:#0b5566}
.sticky{position:sticky;top:8px}
.tree .li{padding-left:calc(8px + var(--d,0) * 18px)}
.ptab td,.ptab th{font-size:14px}
.bh{margin:14px 0 4px;font-size:15px}
.grip{cursor:grab;color:#8a93a0;padding:0 6px 0 2px;user-select:none;font-size:18px;line-height:1;width:22px;display:inline-block;flex:none}.grip:hover{color:var(--blue)}
.drop-into{outline:2px solid #2a6df4;outline-offset:-2px;background:#e8f0fe}.dlg-bg{position:fixed;inset:0;background:rgba(0,0,0,.45);display:grid;place-items:center;z-index:50;padding:16px}.dlg{background:var(--card,#fff);color:var(--ink);border-radius:12px;padding:20px;max-width:460px;width:100%;box-shadow:0 10px 40px rgba(0,0,0,.3)}.dlg p{margin:0 0 16px;font-size:17px;line-height:1.4}.dlg .bar{justify-content:flex-end;margin:0;border:0;padding:0;background:none}
.dragging{opacity:.4}.drop-before{box-shadow:0 -3px 0 #2a6df4}.drop-after{box-shadow:0 3px 0 #2a6df4}tr.drop-before td{box-shadow:inset 0 3px 0 #2a6df4}tr.drop-after td{box-shadow:inset 0 -3px 0 #2a6df4}
.ptab select,.ptab input{min-height:34px;padding:4px 6px;font-size:14px}.ptab select{min-width:120px}
main{max-width:1600px!important}
.badge{white-space:nowrap}
.ctx{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-left:10px solid var(--bc);border-radius:10px;padding:8px 14px;margin:0 0 12px}.ctx .sw{display:none}.ctxm{min-width:220px}.ctxm select{margin:2px 0 0;font-weight:700;min-height:38px}.ctxl{font-size:12px;color:var(--mut);text-transform:uppercase;letter-spacing:.04em}.ctxt{flex:1;color:var(--ink);font-size:14px}.ctxa{font-size:13px}.cdot{display:inline-block;width:11px;height:11px;border-radius:50%;vertical-align:middle;margin-right:5px}.swatches{display:inline-flex;gap:6px;flex-wrap:wrap}.swatches button{width:28px;height:28px;min-height:0;padding:0;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px var(--line);cursor:pointer}.swatches button.on{box-shadow:0 0 0 3px var(--ink)}
.adhead{position:sticky;top:0;z-index:3;background:#fff;display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:8px 0;border-bottom:2px solid var(--line);margin-bottom:10px}.allbox{background:#f4f6f9;border:1px dashed #b8c1cc;border-radius:10px;padding:8px 12px 10px;margin-bottom:6px}.allh{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);font-weight:700}.bgrp{border:1px solid var(--line);border-left:8px solid var(--bc);border-radius:10px;padding:8px 10px 10px;margin:10px 0;background:#fff}.bgrp.leer{background:#fafbfc;border-style:dashed;border-left-style:solid}.bgh{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin-bottom:4px}
.hi{display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;border-radius:50%;background:#e9f2ff;color:#1d4f9c;font-size:13px;font-weight:700;cursor:pointer;margin-left:4px;vertical-align:middle;font-style:normal;text-transform:none;letter-spacing:0}.hipop{position:absolute;z-index:50;width:330px;background:#fff;border:1px solid #9dbbf0;border-radius:10px;box-shadow:0 6px 20px rgba(0,0,0,.18);padding:10px 12px;font-size:14px;line-height:1.4;font-weight:400;text-transform:none;color:var(--ink)}
.tph{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.tpc summary{cursor:pointer;color:var(--mut);margin-top:8px;font-size:14px}.tpc.dragging{opacity:.5}
.ptab .gchip{padding:2px 8px;font-size:12px;min-height:28px}.ptab .gchips{gap:3px}
.gchips{display:inline-flex;flex-wrap:wrap;gap:4px;align-items:center}.gchip{min-height:32px;padding:3px 10px;border:1px solid var(--line);border-radius:16px;background:#fff;color:#555;font-size:13px;font-weight:600;cursor:pointer}.gchip.on{background:#e9f2ff;border-color:#2c6fd1;color:#1d4f9c}
.place{border:1px solid var(--line);border-radius:10px;padding:10px;margin:8px 0;background:#fafbfc}
.place .g{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:flex-end}
.place .g>div{flex:1 1 130px;min-width:0}
.place .g>.f2{flex:2 1 220px}
.place .g>.ck{flex:0 0 auto}
.place button,.card button,.pane button{white-space:nowrap}
.place .g select{min-width:130px}
.place label{margin:0 0 2px;font-size:12px}
.place select,.place input[type=number]{width:100%;min-height:38px;padding:5px 8px;font-size:15px}
.place .ck{display:flex;gap:14px;align-items:center;min-height:38px}
.place .ck label{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--ink);margin:0}
.place .ck input{width:20px;height:20px;min-height:0}
.empty{padding:30px;text-align:center;color:var(--mut)}
@media(max-width:1250px){.split{grid-template-columns:1fr!important}.sticky{position:static}.list{max-height:50vh}}
</style>
"""

ADMIN_PAGE = HEAD.replace("</head>", EXTRA_CSS + "</head>") + """
<h1>Konfiguration <span class="muted" style="font-size:15px">(am PC)</span></h1>
<div class="cfg"><nav class="snav" id="tabs"></nav><div id="content"><div id="crumb" class="crumb"></div><div id="app" class="muted">Lade …</div></div></div>
{% raw %}<script>
""" + COMMON_JS + """
let TL={};
const ARTEN=['Fahrzeugprüfung','Bereich','Schrank','Fach','Staufach','Tasche','Rucksack','Mappe','Modultasche'];
const PRUEF=['Menge','Vorhanden','Funktion','Messwert','Gerätecheck'];
let KATS=[];
let fGer=false;let A=null,tab=(location.hash||'').slice(1)||'typen',q='',fGilt='',fKat='',fVerf=false,fMehr=false,selA=null,selC=null;
const NAV=[
 ['Fahrzeuge',[['typen','Fahrzeugtypen'],['liste','Baureihen & Soll-Listen'],['regel','Regelfahrzeuge'],['ersatz','Ersatzfahrzeuge']]],
 ['Soll-Liste (Inhalt)',[['fahrzeugpr','Fahrzeugprüfung'],['behaelter','Behältnisse'],['geraete','Geräte'],['artikel','Artikel']]],
 ['Nachfüllen & Bestellung',[['kat','Kategorien'],['nachl','Nachfülllisten']]],
 ['Organisation',[['wachen','Rettungswachen']]],
 ['System',[['sys','Einstellungen']].concat(ME.rolle==='admin'?[['benutzer','User']]:[])]];
const VIEWS={artikel:()=>vArtikel(),behaelter:()=>vBehaelter(false),geraete:()=>vGeraete(),fahrzeugpr:()=>vBehaelter(true),kat:()=>vKat(),nachl:()=>vNachl(),liste:()=>vListe(),regel:()=>{fzMode='regel';return vFz();},ersatz:()=>{fzMode='ersatz';return vFz();},typen:()=>vTypen(),wachen:()=>vWachen(),sys:()=>vSys(),benutzer:()=>vUsers()};
const cnt=k=>!A?'':({geraete:Object.values(A.arts||{}).filter(a=>a.geraet).length,artikel:Object.keys(A.arts||{}).length,kat:A.kategorien.length,nachl:A.nachlisten.length,liste:A.templates.length,regel:A.rufnamen.length,ersatz:A.kennzeichen.filter(x=>x.ersatz).length,typen:Object.keys(A.typen).length,wachen:A.wachen.length,benutzer:A.users?A.users.benutzer.length:''})[k]||'';
const KEYS={f:'fahrzeugpr',b:'behaelter',g:'geraete',a:'artikel',k:'kat',e:'sys',u:'benutzer'};
const keyOf=k=>(Object.entries(KEYS).find(([x,v])=>v===k)||[''])[0];
document.addEventListener('keydown',ev=>{
  if(ev.ctrlKey||ev.altKey||ev.metaKey||ev.shiftKey||!A)return;
  const el=document.activeElement,tg=el&&el.tagName;
  if(tg==='INPUT'||tg==='TEXTAREA'||tg==='SELECT'||(el&&el.isContentEditable))return;
  const t=KEYS[ev.key.toLowerCase()];
  if(!t||!VIEWS[t]||(t==='benutzer'&&ME.rolle!=='admin'))return;
  ev.preventDefault();go(t);});
window.addEventListener('hashchange',()=>{const k=location.hash.slice(1);if(k&&k!==tab&&A){tab=k;render();}});
function go(k){tab=k;try{history.replaceState(null,'','#'+k);}catch(e){}render();window.scrollTo(0,0);}

async function load(){A=await api('/api/admin');if(ME.rolle==='admin')A.users=await api('/api/admin/benutzer');derive();render();showWho();}
function derive(){
  TL=A.typen_kurz;
  KATS=A.kategorien.map(k=>k.name);A.kl={};A.kategorien.forEach(k=>A.kl[k.name]=k.liste);
  A.cmap={};A.tpl={};A.types=[];
  A.allT=A.templates;A.gemT=A.allT.find(t=>t.template.gemeinsam);A.templates=A.allT.filter(t=>!t.template.gemeinsam);
  for(const t of A.allT){A.tpl[t.template.id]=t.template;if(!t.template.gemeinsam)for(const ty of t.template.typen.split(','))if(!A.types.includes(ty))A.types.push(ty);
    for(const c of t.containers)A.cmap[c.id]=c;}
  A.multi=A.templates.length>1;A.tname={};A.templates.forEach(t=>A.tname[t.template.id]=t.template.name);
  A.arts={};
  for(const a of (A.artikel_alle||[]))A.arts[a.id]={id:a.id,name:a.name,geraet:a.geraet?1:0,kategorie:a.kategorie,bestellnr:a.bestellnr,groessen:a.groessen||'',items:[],types:new Set(),soll:0,verf:false};
  const fzA=new Set();
  for(const t of A.templates)for(const i of t.items){
    if(!nonFz(A.cmap[i.container_id])){fzA.add(i.artikel_id);continue;}
    const a=A.arts[i.artikel_id]||(A.arts[i.artikel_id]={id:i.artikel_id,name:i.name,kategorie:i.kategorie,bestellnr:i.bestellnr,items:[],types:new Set(),soll:0,verf:false});
    a.items.push(i);a.soll+=i.soll||0;if(i.verfall)a.verf=true;
    for(const ty of typesOf(i))a.types.add(ty);
  }
  for(const t of A.allT)for(const i of t.items)if(!nonFz(A.cmap[i.container_id]))fzA.add(i.artikel_id);
  for(const id of fzA)if(A.arts[id]&&!A.arts[id].items.length)delete A.arts[id];
  for(const a of Object.values(A.arts)){a.tpls=new Set(a.items.map(i=>i.template_id));a.alle=A.types.every(t=>a.types.has(t))&&A.templates.every(t=>a.tpls.has(t.template.id));}
}
function typesOf(i){const t=A.tpl[i.template_id];return i.gueltig==='alle'?t.typen.split(','):i.gueltig.split(',');}
const gl=a=>!a.items.length?'noch kein Ort':a.alle?'Alle Fahrzeuge':(A.multi&&a.tpls.size<A.templates.length?'in '+a.tpls.size+' von '+A.templates.length+' Baureihen':'nur '+[...a.types].map(t=>TL[t]||t).join(' + '));
function render(){
  if(!VIEWS[tab])tab='typen';
  $('#tabs').innerHTML=NAV.map(([g,items])=>`<div class="grp">${g}</div>`+items.map(([k,v])=>`<a class="${tab===k?'act':''}" onclick="go('${k}')">${v}<span class="n">${cnt(k)}</span><kbd class="key" title="Tastenkürzel">${keyOf(k).toUpperCase()}</kbd></a>`).join('')).join('');
  const g=NAV.find(([g,it])=>it.some(x=>x[0]===tab));
  $('#crumb').textContent=g?g[0]+' › '+g[1].find(x=>x[0]===tab)[1]:'';
  $('#app').innerHTML=VIEWS[tab]();
}

/* ---------------- Artikel ---------------- */
/* skip: Filtergruppe, die bei der Zählung der Chips ausgelassen wird (gilt|kat|verf|mehr) – so zeigt jeder Chip, wie viele Treffer er zur aktuellen Auswahl hätte */
function filtered(skip){
  const s=q.trim().toLowerCase();
  return Object.values(A.arts).filter(a=>{
    if(s&&!a.name.toLowerCase().includes(s))return false;
    if(skip!=='gilt'){
      if(fGilt==='alle'&&!a.alle)return false;
      if(fGilt.startsWith('nur:')){const t=fGilt.slice(4);if(!(a.types.size===1&&a.types.has(t)))return false;}}
    if(skip!=='kat'&&fKat&&a.kategorie!==fKat)return false;
    if(skip!=='verf'&&fVerf&&!a.verf)return false;
    if(skip!=='mehr'&&fMehr&&a.items.length<2)return false;
    if(skip!=='ger'&&fGer&&!a.geraet)return false;
    return true;}).sort((x,y)=>x.name.localeCompare(y.name,'de'));
}
function vArtikel(){
  const L=filtered(),LG=filtered('gilt'),LK=filtered('kat'),LV=filtered('verf'),LM=filtered('mehr'),LD=filtered('ger');
  const chip=(on,lbl,js,cls,n)=>(n===0&&!on)?'':`<span class="chip ${cls||''} ${on?'on':''}" onclick="${js}">${lbl}${n==null?'':' <small>('+n+')</small>'}</span>`;
  if(A.templates.length&&artT!=='alle'&&!A.templates.some(t=>t.template.id===artT))artT=A.templates[0].template.id;
  let h=(artView==='ort'?artBand():'')+`<div class="split"><div class="pane"><div class="bar"><input placeholder="Artikel suchen …" value="${esc(q)}" oninput="q=this.value;keepFocus(this)" id="srch" style="flex:1"><button onclick="newArt=!newArt;render()">${newArt?'Abbrechen':'+ Neuer Artikel'}</button></div>${newArt?newArtForm():''}
   <div class="chipbar">${chip(fGilt==='','Alle',"fGilt='';render()",'',LG.length)}${chip(fGilt==='alle','✔ Auf allen Fahrzeugen',"fGilt='alle';render()",'all',LG.filter(a=>a.alle).length)}${A.types.length>1?A.types.map(t=>chip(fGilt==='nur:'+t,'nur '+(TL[t]||t),"fGilt='nur:"+t+"';render()",'',LG.filter(a=>a.types.size===1&&a.types.has(t)).length)).join(''):''}</div>
   <div class="chipbar">${chip(fKat==='','Alle Kategorien',"fKat='';render()",'',LK.length)}${KATS.map(k=>chip(fKat===k,k,"fKat='"+k.replace(/'/g,"\\'")+"';render()",'',LK.filter(a=>a.kategorie===k).length)).join('')}${chip(fVerf,'Mit Verfallsdatum',"fVerf=!fVerf;render()",'',LV.filter(a=>a.verf).length)}${chip(fMehr,'An mehreren Orten',"fMehr=!fMehr;render()",'',LM.filter(a=>a.items.length>=2).length)}${chip(fGer,'Medizingeräte',"fGer=!fGer;render()",'',LD.filter(a=>a.geraet).length)}</div>
   <div class="chipbar"><span class="muted" style="align-self:center">Ansicht:</span>${[['ort','Nach Ort'],['kat','Nach Kategorie'],['liste','Liste']].map(([k,l])=>`<span class="chip ${artView===k?'on':''}" onclick="artView='${k}';render()">${l}</span>`).join('')}${artView!=='liste'?`<span class="chip" onclick="treeAll(true)">alle auf</span><span class="chip" onclick="treeAll(false)">alle zu</span>`:''}</div>
   <div class="muted">${L.length} Artikel</div><div class="list ${artView!=='liste'?'tree':''}">`;
  const det='</div></div><div class="pane sticky">'+(A.arts[selA]?aDetail(A.arts[selA]):'<div class="empty">Artikel links anklicken, um alle Orte und Sollmengen zu sehen und zu ändern.</div>')+'</div></div>';
  if(artView!=='liste')return h+artTree(L)+det;
  return h+(L.map(a=>artRow(a)).join('')||'<div class="empty">Keine Treffer.</div>')+det;
}
let artView='ort';const openN=new Set();
function artRow(a,d,quick){return `<div class="li ${selA===a.id?'sel':''}" style="--d:${d||0}" onclick="selA=${a.id};render()"><span class="n">${esc(a.name)}</span>`+(quick?`<button class="small" onclick="event.stopPropagation();placeDlg(${a.id},${artT},null)">+ aufnehmen</button>`:'')
    +(a.geraet?'<span class="badge b-med">Gerät</span>':'')+(a.alle?(d?'':'<span class="badge b-all">Alle Fahrzeuge</span>'):`<span class="badge b-part">${esc(gl(a))}</span>`)
    +(A.kl[a.kategorie]!==(A.nachlisten[0]||{}).name?`<span class="badge b-med">${esc(a.kategorie)}</span>`:a.kategorie!=='Allgemein'?`<span class="badge b-hyg">${esc(a.kategorie)}</span>`:'')
    +(a.groessen?`<span class="badge b-part">Größen: ${esc(a.groessen)}</span>`:'')+`<span class="m">${a.items.length} Ort${a.items.length===1?'':'e'} · ${a.soll||'–'}×</span></div>`;}
const NOT_IN='Nicht in dieser Baureihe';
function artTree(L){
  const SEP=' \u203a ',root={k:'',kids:new Map(),arts:new Map(),sort:0};
  const one=artView==='ort'&&artT!=='alle';
  const put=(path,a,srts)=>{let n=root;path.forEach((p,i)=>{const sv=Array.isArray(srts)?srts[i]:srts;if(!n.kids.has(p))n.kids.set(p,{k:path.slice(0,i+1).join('|'),name:p,kids:new Map(),arts:new Map(),sort:sv});const c=n.kids.get(p);c.sort=Math.min(c.sort,sv);n=c;});n.arts.set(a.id,a);};
  const chain=c=>{const l=[];while(c){l.unshift(c);c=c.parent_id?A.cmap[c.parent_id]:null;}return l;};
  for(const a of L){
    if(artView==='kat'){put([a.kategorie||'Allgemein'],a,0);continue;}
    if(!a.items.length){put(['Ohne Ort'],a,1e9);continue;}
    if(one){const its=a.items.filter(i=>i.template_id===artT);
      if(!its.length){put([NOT_IN],a,2e9);continue;}
      for(const it of its){const c=A.cmap[it.container_id];if(c){const ch=chain(c);put(ch.map(x=>x.name),a,ch.map(x=>x.sort||0));}}
      continue;}
    for(const it of a.items){const c=A.cmap[it.container_id];if(c)put(c.pfad.split(SEP),a,c.sort||0);}
  }
  const filt=!!(q||fGilt||fKat||fVerf||fMehr||fGer);
  const cnt=n=>{const s=new Set(n.arts.keys());n.kids.forEach(c=>cnt(c).forEach(x=>s.add(x)));n.all=s;return s;};
  cnt(root);
  const draw=(n,d)=>{let h='';const kids=[...n.kids.values()].sort((x,y)=>artView==='kat'?x.name.localeCompare(y.name,'de'):(x.sort-y.sort||x.name.localeCompare(y.name,'de')));
    for(const c of kids){const open=filt||openN.has(c.k);
      h+=`<div class="li" style="--d:${d};font-weight:600;background:${c.name===NOT_IN&&one?'#fff7ed':'#f3f4f6'}" onclick="tgN('${encodeURIComponent(c.k)}')"><span class="n">${open?'\u25be':'\u25b8'} ${esc(c.name)}</span><span class="m">${c.all.size} Artikel</span></div>`;
      if(open){h+=draw(c,d+1);[...c.arts.values()].sort((x,y)=>x.name.localeCompare(y.name,'de')).forEach(a=>h+=artRow(a,d+1,one&&c.name===NOT_IN&&!d));}}
    return h;};
  return draw(root,0)||'<div class="empty">Keine Treffer.</div>';
}
function tgN(k){k=decodeURIComponent(k);openN.has(k)?openN.delete(k):openN.add(k);render();}
function treeAll(on){openN.clear();if(on){for(const c of Object.values(A.cmap)){const ps=c.pfad.split(' \u203a ');ps.forEach((_,i)=>openN.add(ps.slice(0,i+1).join('|')));}for(const k of KATS)openN.add(k);openN.add('Ohne Ort');openN.add(NOT_IN);}render();}
let newArt=false,artT=null;
function artBand(){
  const tp=artT==='alle'?null:A.tpl[artT],col=tp?colOf(artT):'#64748b';
  return `<div class="ctx" style="--bc:${col}"><div class="ctxm"><div class="ctxl">Orte-Ansicht für</div><select onchange="artT=this.value==='alle'?'alle':+this.value;render()"><option value="alle" ${artT==='alle'?'selected':''}>Alle Baureihen (Orte mit gleichem Namen zusammengefasst)</option>${A.templates.map(t=>`<option value="${t.template.id}" ${t.template.id===artT?'selected':''}>${esc(t.template.name)}</option>`).join('')}</select></div><div class="ctxt">${tp?'Der Baum zeigt genau die Behältnisse dieser Baureihe ('+esc(tp.typen.split(',').map(x=>TL[x]||x).join(' + '))+'). Artikel, die hier fehlen, stehen unter „'+NOT_IN+'“.':'Achtung: Orte verschiedener Baureihen werden nur nach Namen zusammengefasst. Zum genauen Pflegen eine einzelne Baureihe wählen.'}</div></div>`;}
function newArtForm(){return `<div class="card" style="margin:8px 0"><h3 style="margin-top:0">Neuer Artikel</h3><div class="grid"><div style="grid-column:1/-1"><label>Name</label><input id="na_n" placeholder="z. B. Einmalhandschuhe M"></div>
  <div><label>Kategorie</label><select id="na_k">${KATS.map(k=>`<option>${esc(k)}</option>`).join('')}</select></div>
  <div><label>Bestellnummer / PZN</label><input id="na_b"></div>
  <div class="f2"><label>Größen / Varianten (optional) ${hi('groessen')}</label><input id="na_s" placeholder="z. B. Gr. 3, Gr. 4, Gr. 5"></div>
  <div><label>Medizingerät ${hi('geraet')}</label><select id="na_g"><option value="0">nein</option><option value="1">ja</option></select></div></div>
  <div class="bar"><button class="pri" onclick="saveArt()">Artikel anlegen</button><span class="muted">Den Ort im Fahrzeug ordnest du danach rechts zu.</span></div></div>`;}
async function saveArt(){const n=($('#na_n').value||'').trim();if(!n)return alert('Bitte einen Namen angeben.');
  try{const r=await api('/api/admin/artikel',{name:n,kategorie:$('#na_k').value,bestellnr:$('#na_b').value,groessen:$('#na_s').value,geraet:+$('#na_g').value});
    newArt=false;q='';fGilt='';fKat='';fVerf=false;fMehr=false;selA=r.id;await reload();toast('Artikel angelegt');}catch(e){alert(e.message);}}
function keepFocus(el){const p=el.selectionStart;render();const n=$('#srch');n.focus();n.setSelectionRange(p,p);}
function aDetail(a){
  const nB=new Set(a.items.map(i=>i.template_id)).size;
  let h=`<div class="adhead"><h2 style="margin:0">${esc(a.name)}</h2> ${a.alle?'<span class="badge b-all">Alle Fahrzeuge</span>':'<span class="badge b-part">'+esc(gl(a))+'</span>'}<span class="muted" style="font-size:13px">${a.items.length} Ort(e) in ${nB} Baureihe(n)</span></div>
   <div class="allbox"><div class="allh">Gilt für alle Orte dieses Artikels</div>
   <div class="grid"><div><label>Name</label><input value="${esc(a.name)}" onchange="aPatchC(${a.id},'name',this.value,this)"></div>
   <div><label>Kategorie</label><select onchange="aPatchC(${a.id},'kategorie',this.value,this)">${KATS.map(k=>`<option ${k===a.kategorie?'selected':''}>${esc(k)}</option>`).join('')}</select></div>
   <div><label>Bestellnummer / PZN</label><input value="${esc(a.bestellnr)}" onchange="aPatch(${a.id},{bestellnr:this.value})"></div>
   <div class="f2"><label>Größen / Varianten (kommagetrennt, leer = keine) ${hi('groessen')}</label><input value="${esc(a.groessen||'')}" placeholder="z. B. Gr. 3, Gr. 4, Gr. 5" onchange="aPatch(${a.id},{groessen:this.value})"><div class="muted" style="font-size:13px">Das Soll gilt dann <b>je Größe</b>. Im Check steht ein Eintrag; bei Mangel wird nach der Größe gefragt.</div></div>
   <div><label>Medizingerät ${hi('geraet')}</label><select onchange="aPatch(${a.id},{geraet:+this.value})"><option value="0" ${a.geraet?'':'selected'}>nein</option><option value="1" ${a.geraet?'selected':''}>ja (erscheint unter „Geräte“)</option></select></div></div></div>
   <h3>Orte im Fahrzeug – je Baureihe (${a.items.length})</h3><div class="muted" style="font-size:13px;margin:-4px 0 6px">Diese Angaben gelten nur für den jeweiligen Ort.</div>`;
  const row=i=>`<tr><td style="min-width:200px">${contSel(i)}</td>
    <td><input type="number" min="0" style="width:64px" value="${i.soll==null?'':i.soll}" onchange="iPatch(${i.id},{soll:this.value})"></td>
    <td>${giltSel(i)}</td>
    <td><select onchange="iPatch(${i.id},{pruefart:this.value})">${PRUEF.map(p=>`<option ${p===i.pruefart?'selected':''}>${p}</option>`).join('')}</select></td>
    <td><input value="${esc(i.hinweis||'')}" placeholder="optional" style="min-width:130px" onchange="iPatch(${i.id},{hinweis:this.value})"></td>
    <td style="text-align:center"><input type="checkbox" title="Verfall" ${i.verfall?'checked':''} onchange="iPatch(${i.id},{verfall:this.checked?1:0})"></td>
    <td><button class="small" title="Nur diesen Ort entfernen" onclick="iDel(${i.id})">✕</button></td></tr>`;
  const miss=A.templates.filter(t=>!a.items.some(i=>i.template_id===t.template.id));
  h+=A.templates.map(t=>{const tid=t.template.id,its=a.items.filter(i=>i.template_id===tid),ty=t.template.typen.split(',').map(x=>TL[x]||x).join(' + ');
    const opts=treeConts(tid).filter(c=>!isFzPr(c)).map(c=>`<option value="${c.id}">${c.parent_id?'\u00a0\u00a0\u00a0':''}${esc(c.parent_id?c.name:c.pfad)}</option>`).join('');
    const add=opts?`<div class="bar" style="margin:6px 0 0"><b>${its.length?'+ Weiterer Ort':'Hinzufügen'}:</b><select id="addc_${tid}" style="max-width:320px">${opts}</select><input id="adds_${tid}" type="number" min="0" placeholder="Soll" style="width:80px"><button onclick="addPlace(${a.id},${tid})">${its.length?'Hinzufügen':'In diese Baureihe aufnehmen'}</button></div>`:'<div class="muted">In dieser Baureihe gibt es noch keine Behältnisse.</div>';
    const col=colOf(tid);
    return `<div class="bgrp ${its.length?'':'leer'}" style="--bc:${col}"><div class="bgh"><i class="cdot" style="background:${col}"></i><b>${esc(t.template.name)}</b>${artView==='ort'&&artT===tid?' <span class="badge b-part">im Baum links</span>':''} <span class="muted">(${ty})</span>${its.length?'':' <span class="badge b-part">nicht vorhanden</span>'}</div>`
      +(its.length?`<div style="overflow:auto"><table class="ptab"><tr><th>Behältnis</th><th>Soll</th><th>Gilt für ${hi('gilt')}</th><th>Prüfart ${hi('pruefart')}</th><th>Hinweis ${hi('hinweis')}</th><th>Verfall</th><th></th></tr>${its.map(row).join('')}</table></div>`:'')+add+'</div>';}).join('');
  if(A.multi&&a.items.length&&miss.length)h+=`<div class="bar"><button onclick="applyAll(${a.id})">In allen Baureihen anwenden</button><span class="muted">Fehlt in: ${miss.map(t=>esc(t.template.name)).join(', ')}. Legt den Artikel dort in das Behältnis mit gleichem Namen (Soll, Prüfart und Verfall werden übernommen). Wo es keins gibt, bleibt er offen.</span></div>`;
  h+=`<div class="bar"><span>Doppelt vorhanden?</span><select id="mrg" style="max-width:260px"><option value="">Zusammenführen mit …</option>${Object.values(A.arts).filter(x=>x.id!==a.id).sort((x,y)=>x.name.localeCompare(y.name,'de')).map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join('')}</select><button onclick="merge(${a.id})">Zusammenführen</button><button class="bad" onclick="aDel(${a.id})">Überall entfernen</button></div>`;
  return h;
}
async function aPatchC(id,key,val,el){
  const a=A.arts[id];if(!a)return;if(val===a[key])return;
  const n=new Set(a.items.map(i=>i.template_id)).size;
  if(a.items.length>1||n>1){
    const was=key==='name'?a.name:a.kategorie;
    if(!await askYN('<b>'+(key==='name'?'Name':'Kategorie')+'</b> von „'+esc(a.name)+'“ ändern: <b>'+esc(was)+'</b> → <b>'+esc(val)+'</b>?<br><span class="muted" style="font-size:14px">Das gilt für alle '+a.items.length+' Orte in '+n+' Baureihe(n).</span>','Ja, ändern')){render();return;}}
  aPatch(id,{[key]:val});}
/* Prüfbereiche der Fahrzeugprüfung sind keine Lagerorte für Artikel */
const isFzPr=c=>{while(c.parent_id&&A.cmap[c.parent_id])c=A.cmap[c.parent_id];return c.art==='Fahrzeugprüfung';};
/* Behältnisse einer Baureihe in Baumreihenfolge (wie unter „Behältnisse“): Oberebene nach Sortierung, darunter deren Unterfächer */
function treeConts(tid){const l=Object.values(A.cmap).filter(c=>c.template_id===tid),out=[];
  const walk=p=>l.filter(c=>(c.parent_id||null)===p).sort((a,b)=>a.sort-b.sort||a.id-b.id).forEach(c=>{out.push(c);walk(c.id);});walk(null);return out;}
function contSel(i){return `<select style="width:100%" onchange="iPatch(${i.id},{container_id:this.value})">${treeConts(i.template_id).filter(c=>(!isFzPr(c)||c.id==i.container_id)).map(c=>`<option value="${c.id}" ${c.id==i.container_id?'selected':''}>${esc(c.pfad)}</option>`).join('')}</select>`;}
function giltTxt(i){const ty=A.tpl[i.template_id].typen.split(',');if(i.gueltig==='alle')return ty.length>1?'alle ('+ty.map(x=>TL[x]||x).join('+')+')':'alle';const g=i.gueltig.split(',');return (g.length>1?'nur ':'nur ')+g.map(x=>TL[x]||x).join(' + ');}
/* Gilt für: je Fahrzeugtyp ein Schalter (Mehrfachauswahl). Alle angeklickt = "alle". */
function giltChips(cur,ty,onclk,disabledHint){
  const sel=cur==='alle'?ty:cur.split(',');
  if(ty.length<2)return `<span class="gchips"><span class="gchip on" style="opacity:.6;cursor:default">${esc(TL[ty[0]]||ty[0])}</span><span class="muted" style="font-size:12px;margin-left:6px">${disabledHint||'Diese Baureihe hat nur einen Fahrzeugtyp.'}</span></span>`;
  return `<span class="gchips">${ty.map(x=>`<button type="button" class="gchip ${sel.includes(x)?'on':''}" onclick="${onclk(x,sel)}">${esc(TL[x]||x)}</button>`).join('')}</span>`;}
function giltNext(sel,x,ty){const n=sel.includes(x)?sel.filter(y=>y!==x):sel.concat([x]);if(!n.length){toast('Mindestens ein Fahrzeugtyp muss gewählt bleiben');return null;}return ty.filter(y=>n.includes(y));}
function giltSel(i){const ty=A.tpl[i.template_id].typen.split(',');
  return giltChips(i.gueltig,ty,(x,sel)=>`iGilt(${i.id},'${x}')`);}
function iGilt(id,x){const i=findItem(id);const ty=A.tpl[i.template_id].typen.split(',');const sel=i.gueltig==='alle'?ty:i.gueltig.split(',');const n=giltNext(sel,x,ty);if(!n)return;iPatch(id,{gueltig:n.join(',')});}
function findItem(id){for(const t of A.allT.concat(A.gemT?[A.gemT]:[]))for(const i of t.items)if(i.id==id)return i;return null;}

/* ---------------- Behältnisse ---------------- */
let selT=null,fzMehr=false,fLuecke=false;
/* Kurzhilfe: ⓘ neben Feldern; ausführlich unter /hilfe (Datei hilfe/admin.md) */
const HELP={
 art:'<b>Art</b> ist nur eine Beschriftung (erscheint im Check und im Prüfprotokoll). Sie steuert nichts. Herausnehmbar macht ein Behältnis erst „Mobil“.',
 mobil:'<b>Mobil: ja</b> = Tasche, Rucksack oder Mappe, die man aus dem Fahrzeug nimmt. Nur dann wird der Standort im Fahrzeug angezeigt.',
 standort:'Wo das mobile Behältnis im Fahrzeug liegt, z. B. „Deckenfach“. Wird im Check angezeigt (nur bei „Mobil: ja“).',
 gilt:'Für welche <b>Fahrzeugtypen</b> der Eintrag im Check erscheint. Mehrere Typen gleichzeitig sind möglich, mindestens einer muss bleiben. Alle angeklickt = „alle“.',
 groessen:'Kommagetrennt, z. B. „Gr. 3, Gr. 4“. Im Check steht ein Eintrag; bei einem Mangel wird die betroffene Größe abgefragt. Das <b>Soll gilt je Größe</b>.',
 geraet:'Medizingeräte erscheinen unter „Geräte“ mit einer Übersicht je Baureihe und Fahrzeugtyp.',
 hinweis:'Optionaler Zusatz, der im Check als graue Zeile unter dem Namen steht, z. B. „Stand zwischen Min und Max“. Gilt nur für diesen Ort. Leer = keine Zeile.',
 pruefart:'<b>Menge</b>/<b>Vorhanden</b>: ein Mangel kommt in die Auffüll- und Bestellliste. <b>Funktion</b>/<b>Messwert</b>/<b>Gerätecheck</b>: ein Mangel ist ein Fehler (Fehlerübersicht), es wird nichts nachbestellt.'};
const hi=k=>`<span class="hi" tabindex="0" role="button" title="Hilfe" onclick="hiTg(event,'${k}')">ⓘ</span>`;
function hiClose(){document.querySelectorAll('.hipop').forEach(x=>x.remove());}
function hiTg(e,k){e.preventDefault();e.stopPropagation();hiClose();const r=e.target.getBoundingClientRect(),d=document.createElement('div');d.className='hipop';
  d.innerHTML=HELP[k]+' <a href="/hilfe" target="_blank">Mehr in der Hilfe</a>';d.style.top=(window.scrollY+r.bottom+6)+'px';d.style.left=Math.max(8,Math.min(window.scrollX+r.left-20,window.innerWidth-350))+'px';document.body.appendChild(d);}
document.addEventListener('click',e=>{if(!e.target.closest('.hipop'))hiClose();});
document.addEventListener('keydown',e=>{if(e.key==='Escape')hiClose();});
const GREY='#94a3b8',FARBEN=['#2563eb','#16a34a','#ea580c','#9333ea','#0891b2','#db2777','#ca8a04','#475569'];
const colOf=tid=>{const t=A.tpl[tid];return t&&t.farbe?t.farbe:GREY;};
const dot=tid=>`<i class="cdot" style="background:${colOf(tid)}"></i>`;
/* Kontextband: zeigt dauerhaft, in welcher Baureihe man gerade arbeitet */
function ctxBand(TS,T,fz){
  const tp=T.template,gem=!!tp.gemeinsam,col=gem?'#64748b':colOf(tp.id),ty=tp.typen.split(',').map(x=>TL[x]||x).join(' + ');
  const sel=TS.length>1?`<select onchange="selT=+this.value;selC=null;render()">${TS.map(t=>`<option value="${t.template.id}" ${t.template.id===tp.id?'selected':''}>${t.template.gemeinsam?'Für alle Baureihen (gemeinsam)':esc(t.template.name)}</option>`).join('')}</select>`:`<b>${esc(tp.name)}</b>`;
  return `<div class="ctx" style="--bc:${col}"><span class="sw"></span><div class="ctxm"><div class="ctxl">${fz?'Du bearbeitest die Prüfliste für':'Du bearbeitest die Baureihe'}</div>${sel}</div><div class="ctxt">Gilt für: <b>${esc(gem?'alle Baureihen ('+ty+')':ty)}</b></div>${gem?'':`<a href="#" class="ctxa" onclick="go('liste');return false">Farbe ändern …</a>`}</div>`;}
function vBehaelter(fz){
  const W=fz?{n:'Prüfbereiche',e:'Prüfbereich',neu:'Neuer Prüfbereich (oberste Ebene), z. B. Beleuchtung',art:'Fahrzeugprüfung'}:{n:'Behältnisse',e:'Behältnis',neu:'Neues Behältnis (oberste Ebene), z. B. Schrank links',art:null};
  if(!fz&&!A.templates.length)return '<div class="card empty">Noch keine Baureihe angelegt. Bitte zuerst unter „Baureihen & Soll-Listen“ eine Baureihe anlegen.</div>';
  const TS=fz&&A.gemT?[A.gemT].concat(A.templates):A.templates;
  if(!TS.some(t=>t.template.id===selT))selT=TS[0].template.id;
  const T=TS.find(t=>t.template.id===selT),isG=!!T.template.gemeinsam,all=T.containers,top0={};all.forEach(c=>top0[c.id]=c);
  const topArt=c=>{while(c.parent_id&&top0[c.parent_id])c=top0[c.parent_id];return c.art;};
  const conts=all.filter(c=>(topArt(c)==='Fahrzeugprüfung')===fz),byId={};conts.forEach(c=>byId[c.id]=c);
  if(selC&&!byId[selC])selC=null;
  const kids=p=>conts.filter(c=>(c.parent_id||null)===(p||null)).sort((a,b)=>a.sort-b.sort||a.id-b.id);
  const sub=id=>{const s=new Set([id]);let ch=true;while(ch){ch=false;for(const c of conts)if(c.parent_id&&s.has(c.parent_id)&&!s.has(c.id)){s.add(c.id);ch=true;}}return s;};
  const cnt=id=>{const k=sub(id);return T.items.filter(i=>k.has(i.container_id)).length;};
  const rows=[];const walk=(p,d)=>kids(p).forEach(c=>{rows.push([c,d]);walk(c.id,d+1);});walk(null,0);
  let h=ctxBand(TS,T,fz)+`<div class="split"><div class="pane">`
   +(fz?`<div class="muted" style="margin-top:6px">${isG?'Diese Prüfpunkte gelten für <b>alle Baureihen</b> und werden nur hier gepflegt. „Gilt für“ schränkt auf einen Fahrzeugtyp ein.':'Hier nur <b>Besonderheiten dieser Baureihe</b>. Alles, was für alle Fahrzeuge gleich ist, steht unter „Für alle Baureihen“.'}</div><div class="bar">${isG?'':`<button class="small" onclick="fzUebernehmen(${T.template.id})">⇪ In gemeinsame Liste übernehmen</button>`}<button class="small" onclick="fzBereinigen()">Doppelte entfernen</button></div>`:'')
   +`<div class="muted" style="margin-top:6px">${conts.length} ${W.n}. Anklicken zeigt den Inhalt. Am Griff ⠿ ziehen: an den Rand einer Zeile = sortieren, in die Mitte einer Zeile = dort hinein verschieben.</div>
   <div class="bar"><input id="nc_top" placeholder="${W.neu}" style="flex:1;min-width:160px"><button onclick="addCont(null,${fz?1:0})">+ Anlegen</button></div>
   <div class="list tree">`
   +(rows.map(([c,d])=>`<div class="li ${selC===c.id?'sel':''}" style="--d:${d}" data-sort="container" data-group="${c.parent_id||0}" data-id="${c.id}" onclick="selC=${c.id};render()"><span class="grip" title="Ziehen: Reihenfolge ändern oder in ein anderes Behältnis verschieben">⠿</span><span class="n">${esc(c.name)}</span>${c.mobil?'<span class="badge b-part">mobil</span>':''}<span class="m">${cnt(c.id)} Pos.</span></div>`).join('')||`<div class="empty">Noch keine ${W.n}. Oben das erste anlegen.</div>`)
   +'</div></div><div class="pane sticky">';
  const c=byId[selC];
  if(!c)h+=`<div class="empty">${W.e} links anklicken.</div>`;
  else{
    const items=T.items.filter(i=>i.container_id===c.id),sibs=kids(c.parent_id||null),ix=sibs.findIndex(x=>x.id===c.id);
    h+=`<h2 style="margin-top:0">${esc(c.pfad)}</h2>
     <div class="grid"><div style="grid-column:1/-1"><label>Name</label><input value="${esc(c.name)}" onchange="cPatch(${c.id},{name:this.value})"></div>
     ${fz?'':`     <div><label>Art ${hi('art')}</label><select onchange="cPatch(${c.id},{art:this.value})">${ARTEN.concat(ARTEN.includes(c.art)?[]:[c.art]).filter(a=>a!=='Fahrzeugprüfung'||c.art===a).map(a=>`<option ${a===c.art?'selected':''}>${a}</option>`).join('')}</select></div>
     ${giltCont(c,T)}
     <div><label>Mobil (Tasche/Rucksack/Mappe) ${hi('mobil')}</label><select onchange="cPatch(${c.id},{mobil:+this.value})"><option value="0" ${c.mobil?'':'selected'}>nein</option><option value="1" ${c.mobil?'selected':''}>ja</option></select></div>
     <div style="grid-column:1/-1"><label>Standort im Fahrzeug ${c.mobil?'(wird im Check angezeigt)':''} ${hi('standort')}</label><input value="${esc(c.standort)}" placeholder="z. B. Deckenfach" onchange="cPatch(${c.id},{standort:this.value})"></div>`}</div>
     <div class="bar"><button class="small" ${ix<=0?'disabled':''} onclick="moveCont(${c.id},-1)">▲ nach oben</button><button class="small" ${ix>=sibs.length-1?'disabled':''} onclick="moveCont(${c.id},1)">▼ nach unten</button>
      <input id="nc_sub" placeholder="${fz?'Unterpunkt anlegen, z. B. Beleuchtung':'Unterfach anlegen, z. B. Fach 1'}" style="flex:1;min-width:140px"><button onclick="addCont(${c.id})">${fz?'+ Unterpunkt':'+ Unterfach'}</button><button class="small" onclick="delCont(${c.id})">✕ ${W.e} löschen</button>${fz?'':`<button class="small" onclick="copyDlg(${c.id})">⧉ Kopieren …</button>`}</div>
     <h3>${fz?'Prüfpunkte':'Direkt enthaltene Artikel'} (${items.length})</h3>`;
    const vs=!fz||fzMehr||items.some(i=>i.verfall);
    h+=items.length?'<div style="overflow:auto;max-height:46vh"><table class="ptab"><tr><th>'+(fz?'Prüfpunkt':'Artikel')+'</th><th>Soll</th><th>Gilt für '+hi('gilt')+'</th>'+(fz?'<th>Hinweis '+hi('hinweis')+'</th>':'')+(vs?'<th>Verfall</th>':'')+(fz?'<th></th>':'')+'</tr>'+items.map(i=>{const a=A.arts[i.artikel_id];
      return `<tr data-sort="item" data-group="${c.id}" data-id="${i.id}"><td><span class="grip" title="Ziehen zum Sortieren">⠿</span>${fz?`<input value="${esc(i.name)}" style="width:calc(100% - 28px)" onchange="iPatch(${i.id},{name:this.value})">`:`<a href="#" onclick="selA=${i.artikel_id};go('artikel');return false">${esc(i.name)}</a>${a&&a.alle?' <span class="badge b-all">alle</span>':''}`}</td>${fz?`<td><input type="number" min="0" style="width:62px" value="${i.soll==null?'':i.soll}" onchange="iPatch(${i.id},{soll:this.value})"></td><td>${giltSel(i)}</td><td><input value="${esc(i.hinweis||'')}" placeholder="optional" style="min-width:130px" onchange="iPatch(${i.id},{hinweis:this.value})"></td>${vs?`<td><input type="checkbox" ${i.verfall?'checked':''} onchange="iPatch(${i.id},{verfall:this.checked?1:0})"></td>`:''}<td><button class="small" title="Prüfpunkt löschen" onclick="fzDel(${i.id})">✕</button></td>`:`<td>${i.soll==null?'–':i.soll}</td><td>${giltTxt(i)}</td><td>${i.verfall?'✔':''}</td>`}</tr>`;}).join('')+'</table></div>'+(fz?`<div style="margin:6px 0"><a href="#" class="muted" onclick="fzMehr=!fzMehr;render();return false">${fzMehr?'Verfall-Spalte ausblenden':'Verfall-Spalte einblenden (z. B. Verbandkasten, Feuerlöscher, Plaketten)'}</a></div>`:''):`<div class="muted">${kids(c.id).length?(fz?'':'Dieses Behältnis enthält selbst keine Artikel, nur Unterfächer.'):(fz?'Noch keine Prüfpunkte hinterlegt.':'Noch keine Artikel hinterlegt.')}</div>`;
    h+=fz?`<div class="bar"><b>Neu:</b><input id="nn" placeholder="Prüfpunkt, z. B. Ölstand" style="max-width:240px"><input id="ns" type="number" min="0" placeholder="Soll" style="width:80px"><button onclick="addToC(${c.id})">Hinzufügen</button></div>`:`<div class="bar"><span class="muted">Artikel werden nur unter „Artikel“ gepflegt (Soll, Gilt für, Verfall, Prüfart) und dort diesem Behältnis zugeordnet. Hier siehst du, was drin ist.</span><button class="small" onclick="go('artikel')">→ Zu den Artikeln</button></div>`;
  }
  return h+'</div></div>';
}
async function fzUebernehmen(tid){if(!await askYN('Fahrzeugprüfung dieser Baureihe in die gemeinsame Liste übernehmen?<br><span class="muted" style="font-size:14px">Vorhandene Punkte werden nicht doppelt angelegt. Die Punkte der Baureihe bleiben zunächst bestehen; danach „Doppelte entfernen“ drücken.</span>','Ja, übernehmen'))return;
  try{const r=await api('/api/admin/fahrzeugpruefung/uebernehmen',{template_id:tid});toast(r.neu+' Prüfpunkt(e) übernommen');selT=A.gemT.template.id;selC=null;await reload();}catch(e){alert(e.message);}}
async function fzBereinigen(){if(!await askYN('In allen Baureihen die Prüfpunkte entfernen, die schon in der gemeinsamen Liste stehen?<br><span class="muted" style="font-size:14px">Bereits erfasste Checks bleiben unverändert.</span>','Ja, entfernen'))return;
  try{const r=await api('/api/admin/fahrzeugpruefung/bereinigen',{});toast(r.entfernt+' doppelte(r) Prüfpunkt(e) entfernt');selC=null;await reload();if(r.bleiben&&r.bleiben.length)alert('Diese '+r.bleiben.length+' Prüfpunkt(e) in Baureihen stehen nicht (gleich) in der gemeinsamen Liste und blieben deshalb stehen:'+String.fromCharCode(10)+String.fromCharCode(10)+r.bleiben.slice(0,25).join(String.fromCharCode(10)));}catch(e){alert(e.message);}}
function addCont(parent,fz){const el=$(parent?'#nc_sub':'#nc_top'),n=el.value.trim();if(!n)return alert('Bitte einen Namen angeben.');
  api('/api/admin/container',{template_id:selT,parent_id:parent,name:n,art:(!parent&&fz)?'Fahrzeugprüfung':undefined}).then(async r=>{selC=r.id;toast('Gespeichert');await reload();}).catch(e=>alert(e.message));}
const moveCont=(id,d)=>wrap(api('/api/admin/container/'+id+'/move',{dir:d}));
function delCont(id){const n=(A.templates.find(t=>t.items.some(i=>i.container_id===id))||{items:[]}).items.filter(i=>i.container_id===id).length;if(confirm('Behältnis wirklich löschen?'+(n?'\\n\\nEs enthält noch '+n+' Position(en), die mit gelöscht werden. Die Artikel selbst bleiben unter „Artikel“ erhalten.':'')))api('/api/admin/container/'+id,undefined,'DELETE').then(async()=>{selC=null;toast('Gelöscht');await reload();}).catch(e=>alert(e.message));}

/* ---------------- Liste / Allgemein ---------------- */
function vListe(){
  const tyBoxes=(sel,idp)=>Object.keys(A.typen).map(k=>`<label style="display:inline-flex;gap:6px;align-items:center;margin:0 12px 0 0;color:var(--ink);font-size:15px"><input type="checkbox" style="width:20px;min-height:0" data-k="${k}" ${sel.includes(k)?'checked':''} ${idp?`onchange="tplTypen(${idp})"`:''}>${esc(A.typen_kurz[k])}</label>`).join('');
  const used=id=>A.kennzeichen.filter(k=>k.template_id===id).length;
  const cards=A.templates.map(t=>{const tp=t.template,ty=tp.typen.split(',');return `<div class="card tpc" id="tp${tp.id}" data-sort="baureihe" data-group="b" data-id="${tp.id}" style="border-left:8px solid ${colOf(tp.id)}">
   <div class="tph"><span class="grip" title="Ziehen zum Sortieren">⠿</span><div style="flex:1;min-width:200px"><b style="font-size:17px">${esc(tp.name)}</b> <span class="muted">(${ty.map(x=>TL[x]||x).join(' + ')})</span>
     <div class="muted" style="font-size:13px">Version ${esc(tp.version)} · ${t.items.length} Positionen · ${t.containers.length} Behältnisse · ${used(tp.id)} Kennzeichen</div></div>
     <button class="small" onclick="selT=${tp.id};go('behaelter')">Behältnisse &amp; Artikel</button></div>
   <details ${tplOpen.has(tp.id)?'open':''} ontoggle="this.open?tplOpen.add(${tp.id}):tplOpen.delete(${tp.id})"><summary>Name, Farbe, Fahrzeugtypen, Version, Freigabe …</summary>
   <div class="grid" style="margin-top:8px">
   <div><label>Baureihe / Ausbauer</label><input value="${esc(tp.name)}" onchange="tpl(${tp.id},'name',this.value)"></div>
   <div><label>Version</label><input value="${esc(tp.version)}" onchange="tpl(${tp.id},'version',this.value)"></div>
   <div><label>Freigegeben von</label><input value="${esc(tp.freigabe_von)}" onchange="tpl(${tp.id},'freigabe_von',this.value)"></div>
   <div><label>Freigabedatum</label><input type="date" value="${esc(tp.freigabe_datum)}" onchange="tpl(${tp.id},'freigabe_datum',this.value)"></div></div>
   <label>Farbe (erscheint im Kontextband, bei den Orten, in Geräte und im Check)</label><div class="swatches">${FARBEN.map(f=>`<button type="button" title="${f}" class="${f===tp.farbe?'on':''}" style="background:${f}" onclick="tpl(${tp.id},'farbe','${f}')"></button>`).join('')}</div>
   <div class="bar" id="ty${tp.id}"><b>Gilt für:</b>${tyBoxes(ty,tp.id)}</div>
   <p class="muted" style="font-size:13px">${esc(tp.hinweis)} Neue Checks speichern die Version, mit der sie gestartet wurden.</p>
   <div class="bar"><button class="small" onclick="tplDel(${tp.id})">✕ Baureihe löschen</button></div></details></div>`;}).join('')||'<div class="card empty">Noch keine Baureihe angelegt.</div>';
  const mask=`<details class="card" ${tplOpen.has(0)?'open':''} ontoggle="this.open?tplOpen.add(0):tplOpen.delete(0)"><summary><b>+ Neue Baureihe anlegen</b></summary>
   <p class="muted">Jede Baureihe (z. B. RTW Mercedes Sprinter, Ausbauer X) hat ihre eigene Soll-Liste mit eigener Aufteilung des Fahrzeugraums. Danach ordnest du unter Fahrzeuge die Kennzeichen der Baureihe zu. Die Farbe vergibt die App automatisch, du kannst sie danach ändern.</p>
   <div class="place"><div class="g"><div class="f2"><label>Name der Baureihe</label><input id="nt_n" placeholder="z. B. RTW Mercedes Sprinter (Ausbauer X)"></div>
   <div class="f2"><label>Fahrzeugtypen</label><div class="bar" id="nt_ty" style="margin:0">${tyBoxes([],0)}</div></div>
   <div class="f2"><label>Ausgangspunkt</label><select id="nt_c"><option value="">Leere Liste (von Grund auf)</option>${A.templates.map(t=>`<option value="${t.template.id}">Kopie von: ${esc(t.template.name)}</option>`).join('')}</select></div>
   <div class="ck"><button class="pri" onclick="tplAdd()">Baureihe anlegen</button></div></div></div></details>`;
  return `<p class="muted" style="margin-top:0">Die Reihenfolge gilt überall (Geräte, Kennzeichen-Zuordnung, Auswahllisten). Ohne eigene Reihenfolge wird nach Fahrzeugtyp (${Object.keys(A.typen).map(k=>A.typen_kurz[k]).join(', ')}) und Name sortiert. Am Griff ⠿ ziehen zum Ändern.</p>`+cards+mask;
}
let tplOpen=new Set();
function tplAdd(){const ty=[...document.querySelectorAll('#nt_ty input:checked')].map(x=>x.dataset.k);
  api('/api/admin/template',{name:$('#nt_n').value,typen:ty,copy_from:$('#nt_c').value||null}).then(async r=>{toast('Baureihe angelegt');selT=r.id;await reload();}).catch(e=>alert(e.message));}
function tplTypen(id){const ty=[...document.querySelectorAll('#ty'+id+' input:checked')].map(x=>x.dataset.k);wrap(api('/api/admin/template/'+id,{typen:ty},'PATCH'));}
function tplDel(id){if(confirm('Baureihe samt Soll-Liste, Behältnissen und Positionen löschen?'))wrap(api('/api/admin/template/'+id,undefined,'DELETE'));}
let fzMode='regel';
const BT={ktw:['ktw','nktw'],rtw:['rtw'],nef:['nef']};
const tplFor=types=>A.templates.filter(t=>t.template.typen.split(',').some(x=>types.includes(x)));
const tplOpts=(types,sel,ph)=>{const l=tplFor(types);return (l.length===1&&!sel?'':`<option value="">${ph||'– Baureihe wählen –'}</option>`)+l.map(t=>`<option value="${t.template.id}" ${(t.template.id===sel||(!sel&&l.length===1))?'selected':''}>${esc(t.template.name)}</option>`).join('');};
function nfTpl(){const el=$('#nf_t');if(!el)return;const types=fzMode==='regel'?[$('#nf_typ').value]:BT[$('#nf_b').value];el.innerHTML=tplOpts(types,null);}

const BA={ktw:'ktw',nktw:'ktw',rtw:'rtw',nef:'nef'};
function vFz(){
  const ty=Object.keys(A.typen),w=A.wachen,bn=Object.entries(A.bauart_name);
  const kzById={};A.kennzeichen.forEach(k=>kzById[k.id]=k);
  const used=new Set(A.rufnamen.map(r=>r.regel_kz_id).filter(Boolean));
  const tOpt=(sel)=>ty.map(k=>`<option value="${k}" ${k===sel?'selected':''}>${esc(A.typen_kurz[k])}</option>`).join('');
  const wOpt=(sel)=>'<option value="">– wählen –</option>'+w.map(x=>`<option value="${x.id}" ${x.id===sel?'selected':''}>${esc(x.name)}</option>`).join('');
  const mask=`<div class="card"><h2 style="margin-top:0">${fzMode==='regel'?'Neues Regelfahrzeug anlegen':'Neues Ersatzfahrzeug anlegen'}</h2>
   <p class="muted">${fzMode==='regel'?'Regelfahrzeug: fester Rufname mit Kennzeichen und Rettungswache.':'Ersatzfahrzeug: nur Kennzeichen je Bauart. Es steht beim Check als Alternative zum Regel-Kennzeichen zur Auswahl.'}</p>
   <div class="place"><div class="g">
   ${fzMode==='regel'?`<div><label>Fahrzeugtyp</label><select id="nf_typ" onchange="nfTpl()">${tOpt('ktw')}</select></div>
    <div><label>Rufname</label><input id="nf_rn" placeholder="z. B. 5-83-1" autocomplete="off"></div>
    <div><label>Kennzeichen</label><input id="nf_kz" placeholder="z. B. HG-RK 3002" autocomplete="off"></div>
    <div><label>Rettungswache</label><select id="nf_w">${wOpt(null)}</select></div>
    <div class="f2"><label>Baureihe (Ausbauer)</label><select id="nf_t">${tplOpts(['ktw'],null)}</select></div>`
   :`<div><label>Bauart</label><select id="nf_b" onchange="nfTpl()">${bn.map(([b,n])=>`<option value="${b}">${esc(n)}</option>`).join('')}</select></div>
    <div class="f2"><label>Kennzeichen</label><input id="nf_kz" placeholder="z. B. HG-RK 999" autocomplete="off"></div>
    <div class="f2"><label>Baureihe (Ausbauer)</label><select id="nf_t">${tplOpts(BT[bn[0][0]],null)}</select></div>`}
   <div class="ck"><button class="pri" onclick="nfSave()">Fahrzeug speichern</button></div></div></div></div>`;
  const regel=A.rufnamen.map(r=>{const k=kzById[r.regel_kz_id];return `<div class="place"><div class="g">
   <div><label>Rufname</label><input value="${esc(r.name)}" onchange="rnP(${r.id},{name:this.value})"></div>
   <div><label>Typ</label><select onchange="rnTyp(${r.id},this.value)">${tOpt(r.typ)}</select></div>
   <div><label>Kennzeichen</label><input value="${esc(k?k.kz:'')}" onchange="rnKz(${r.id},this.value)"></div>
   <div><label>Rettungswache</label><select onchange="rnP(${r.id},{wache_id:this.value})">${wOpt(r.wache_id)}</select></div>
   <div class="f2"><label>Baureihe (Ausbauer)</label><select onchange="rnBr(${r.id},this.value)" ${k?'':'disabled'}>${tplOpts([r.typ],k?k.template_id:null)}</select></div>
   <div class="ck"><label><input type="checkbox" ${r.aktiv?'checked':''} onchange="rnP(${r.id},{aktiv:this.checked})">Aktiv</label><button class="small" onclick="rnDel(${r.id})">✕</button></div></div>
   ${r.n_checks?`<div class="hint" style="margin-top:6px">${r.n_checks} Check(s) vorhanden – bleiben unverändert.</div>`:''}</div>`;}).join('')||'<div class="empty">Noch keine Regelfahrzeuge.</div>';
  const krow=k=>`<div class="place"><div class="g">
   <div class="f2"><label>Kennzeichen</label><input value="${esc(k.kz)}" onchange="kzP(${k.id},{kz:this.value})"></div>
   <div><label>Bauart</label><select onchange="kzP(${k.id},{bauart:this.value,template_id:''})">${bn.map(([b,n])=>`<option value="${b}" ${b===k.bauart?'selected':''}>${esc(n)}</option>`).join('')}</select></div>
   <div class="f2"><label>Baureihe (Ausbauer)</label><select onchange="kzP(${k.id},{template_id:this.value})">${tplOpts(BT[k.bauart]||[],k.template_id)}</select></div>
   <div class="ck"><label><input type="checkbox" ${k.aktiv?'checked':''} onchange="kzP(${k.id},{aktiv:this.checked})">Aktiv</label><button class="small" onclick="kzDel(${k.id})">✕</button></div></div>
   ${k.n_checks?`<div class="hint" style="margin-top:6px">${k.n_checks} Check(s) vorhanden – bleiben unverändert.</div>`:''}</div>`;
  const ersatz=bn.map(([b,n])=>{const l=A.kennzeichen.filter(k=>k.bauart===b&&k.ersatz);return l.length?`<h3>${esc(n)}</h3>${l.map(krow).join('')}`:'';}).join('')||'<div class="empty">Noch keine Ersatzfahrzeuge.</div>';
  const orphan=A.kennzeichen.filter(k=>!k.ersatz&&!used.has(k.id));
  if(fzMode==='regel')return mask+`<div class="card"><h2 style="margin-top:0">Regelfahrzeuge (${A.rufnamen.length})</h2>${regel}</div>`;
  return mask+`<div class="card"><h2 style="margin-top:0">Ersatzfahrzeuge</h2>${ersatz}
   ${orphan.length?`<h3>Kennzeichen ohne Rufname</h3><p class="muted">Diese Kennzeichen gehören zu keinem Regelfahrzeug. Als Ersatzfahrzeug markieren oder löschen.</p>${orphan.map(k=>krow(k).replace('onchange="kzP('+k.id+',{aktiv:this.checked})">Aktiv</label>','onchange="kzP('+k.id+',{aktiv:this.checked})">Aktiv</label><label><input type="checkbox" onchange="kzP('+k.id+',{ersatz:this.checked})">Ersatz</label>')).join('')}`:''}</div>`;
}
async function nfSave(){
  const kz=$('#nf_kz').value.trim().toUpperCase();
  if(!kz)return alert('Bitte ein Kennzeichen angeben.');
  try{
    if(fzMode==='ersatz'){
      const b=$('#nf_b').value;
      if(A.kennzeichen.some(k=>k.kz===kz))return alert('Dieses Kennzeichen existiert bereits.');
      const tt=$('#nf_t').value;if(!tt&&tplFor(BT[b]).length>1)return alert('Bitte die Baureihe wählen.');
      await api('/api/admin/kennzeichen',{kz,bauart:b,ersatz:1,template_id:tt||null});
    }else{
      const typ=$('#nf_typ').value,rn=$('#nf_rn').value.trim(),w=$('#nf_w').value,b=BA[typ];
      if(!rn||!w)return alert('Bitte Rufname, Kennzeichen und Rettungswache angeben.');
      if(A.rufnamen.some(r=>r.name.toLowerCase()===rn.toLowerCase()))return alert('Dieser Rufname existiert bereits.');
      let k=A.kennzeichen.find(k=>k.kz===kz);
      if(k&&k.bauart!==b)return alert('Das Kennzeichen ist bereits einer anderen Bauart zugeordnet.');
      const tt=$('#nf_t').value;if(!tt&&tplFor([typ]).length>1)return alert('Bitte die Baureihe wählen.');
      const kid=k?k.id:(await api('/api/admin/kennzeichen',{kz,bauart:b,ersatz:0,template_id:tt||null})).id;
      if(k&&tt)await api('/api/admin/kennzeichen/'+k.id,{template_id:tt},'PATCH');
      const r=await api('/api/admin/rufname',{name:rn,typ,wache_id:w});
      await api('/api/admin/rufname/'+r.id,{regel_kz_id:kid},'PATCH');
    }
    toast('Fahrzeug gespeichert');await reload();
  }catch(e){alert(e.message);await reload();}
}
const rnBr=(id,t)=>{const r=A.rufnamen.find(r=>r.id===id);if(r&&r.regel_kz_id)wrap(api('/api/admin/kennzeichen/'+r.regel_kz_id,{template_id:t},'PATCH'));};
async function rnTyp(id,typ){
  try{const r=A.rufnamen.find(r=>r.id===id);await api('/api/admin/rufname/'+id,{typ},'PATCH');
    if(r.regel_kz_id)await api('/api/admin/kennzeichen/'+r.regel_kz_id,{bauart:BA[typ],template_id:''},'PATCH');ok();}catch(e){alert(e.message);}await reload();}
async function rnKz(id,v){
  v=v.trim().toUpperCase();const r=A.rufnamen.find(r=>r.id===id);
  try{if(!v)return await reload();
    if(r.regel_kz_id)await api('/api/admin/kennzeichen/'+r.regel_kz_id,{kz:v},'PATCH');
    else{const k=await api('/api/admin/kennzeichen',{kz:v,bauart:BA[r.typ],ersatz:0});await api('/api/admin/rufname/'+id,{regel_kz_id:k.id},'PATCH');}
    ok();}catch(e){alert(e.message);}await reload();}
async function rnDel(id){const r=A.rufnamen.find(r=>r.id===id);
  if(!confirm('Regelfahrzeug „'+r.name+'“ löschen? Bereits erfasste Checks bleiben erhalten.'))return;
  try{await api('/api/admin/rufname/'+id,undefined,'DELETE');if(r.regel_kz_id)await api('/api/admin/kennzeichen/'+r.regel_kz_id,undefined,'DELETE');ok();}catch(e){alert(e.message);}await reload();}
const katP=(id,p)=>wrap(api('/api/admin/kategorie/'+id,p,'PATCH'));
const katAdd=()=>wrap(api('/api/admin/kategorie',{name:$('#nk').value}));
function katDel(id){if(confirm('Kategorie löschen?'))wrap(api('/api/admin/kategorie/'+id,undefined,'DELETE'));}
const rnP=(id,p)=>wrap(api('/api/admin/rufname/'+id,p,'PATCH'));
const kzP=(id,p)=>wrap(api('/api/admin/kennzeichen/'+id,p,'PATCH'));
function kzDel(id){if(confirm('Kennzeichen löschen? Bereits erfasste Checks bleiben erhalten.'))wrap(api('/api/admin/kennzeichen/'+id,undefined,'DELETE'));}
function vUsers(){
  const U=A.users,R=Object.entries(U.rollen);
  const row=u=>`<div class="place"><div class="g">
   <div class="f2"><label>Anzeigename (Erfassungsperson)</label><input value="${esc(u.name)}" onchange="uP(${u.id},{name:this.value})"></div>
   <div><label>Benutzername${U.ms?' (= Microsoft-E-Mail)':''}</label><input value="${esc(u.username)}" disabled></div>
   <div><label>Gruppe</label><select onchange="uP(${u.id},{rolle:this.value})">${R.map(([k,v])=>`<option value="${k}" ${k===u.rolle?'selected':''}>${esc(v)}</option>`).join('')}</select></div>
   <div class="ck"><label><input type="checkbox" ${u.aktiv?'checked':''} onchange="uP(${u.id},{aktiv:this.checked})">Aktiv</label>
    <button class="small" onclick="uPw(${u.id})">Passwort setzen</button>${u.id!==U.me?`<button class="small" onclick="uDel(${u.id})">✕</button>`:''}</div></div></div>`;
  return `<div class="card"><h2 style="margin-top:0">User &amp; Gruppen</h2>
   <p class="muted"><b>Prüfer:</b> Checks durchführen und Nachfüllen. <b>Konfiguration/Leitung:</b> zusätzlich Konfiguration, Bestellung und Wiedereröffnen von Checks. <b>Administrator:</b> zusätzlich Benutzerverwaltung.</p>
   ${U.benutzer.map(row).join('')}</div>
   <div class="card"><h2 style="margin-top:0">Neuer Benutzer</h2><div class="place"><div class="g">
    <div class="f2"><label>Anzeigename</label><input id="nu_n"></div><div><label>Benutzername</label><input id="nu_u" autocapitalize="none"></div>
    <div><label>Passwort (mind. 8 Zeichen)${U.ms?' – leer lassen = nur Office 365':''}</label><input id="nu_p" type="text" autocomplete="off"></div>
    <div><label>Gruppe</label><select id="nu_r">${R.map(([k,v])=>`<option value="${k}" ${k==='pruefer'?'selected':''}>${esc(v)}</option>`).join('')}</select></div>
    <div class="ck"><button class="pri" onclick="uAdd()">Benutzer anlegen</button></div></div></div></div>`;
}
const uP=(id,p)=>wrap(api('/api/admin/benutzer/'+id,p,'PATCH'));
function uPw(id){const p=prompt('Neues Passwort (mind. 8 Zeichen):');if(p)uP(id,{pw:p});}
function uDel(id){if(confirm('Benutzer löschen? Bereits erfasste Checks bleiben unverändert.'))wrap(api('/api/admin/benutzer/'+id,undefined,'DELETE'));}
function uAdd(){wrap(api('/api/admin/benutzer',{name:$('#nu_n').value,username:$('#nu_u').value,pw:$('#nu_p').value,rolle:$('#nu_r').value}));}
function vTypen(){
  return `<div class="card"><h2 style="margin-top:0">Fahrzeugtypen</h2><p class="muted">Reihenfolge, Bezeichnung und Kürzel, wie sie überall in der Anwendung angezeigt werden (z. B. im Dropdown beim Check). Bereits erfasste Checks zeigen automatisch die neue Schreibweise.</p>
   <div class="lrow muted" style="font-size:.85em"><span class="grip" style="visibility:hidden">⠿</span><span style="width:26px"></span><span class="grow">Bezeichnung</span><span style="width:110px">Kürzel</span><span style="width:96px"></span></div>
   ${Object.keys(A.typen).map((k,ix,arr)=>`<div class="lrow" data-sort="typ" data-group="" data-id="${k}"><span class="grip" title="Ziehen zum Sortieren">⠿</span><b style="width:26px">${ix+1}.</b><input class="grow" value="${esc(A.typen_name[k])}" onchange="typP('${k}',{name:this.value,kurz:A.typen_kurz['${k}']})" aria-label="Bezeichnung"><input style="width:110px" value="${esc(A.typen_kurz[k])}" onchange="typP('${k}',{name:A.typen_name['${k}'],kurz:this.value})" aria-label="Kürzel"><button class="small" ${ix===0?'disabled':''} onclick="typMove('${k}',-1)" title="nach oben">▲</button><button class="small" ${ix===arr.length-1?'disabled':''} onclick="typMove('${k}',1)" title="nach unten">▼</button></div>`).join('')}</div>`;
}
function vWachen(){
  return `<div class="card"><h2 style="margin-top:0">Rettungswachen</h2><p class="muted">Diese Wachen stehen beim Start eines Checks und bei den Regelfahrzeugen zur Auswahl, in dieser Reihenfolge (▲▼ zum Verschieben). Ein Umbenennen gilt auch für bereits erfasste Checks.</p>
   ${A.wachen.map((w,ix,arr)=>`<div class="lrow" data-sort="wache" data-group="" data-id="${w.id}"><span class="grip" title="Ziehen zum Sortieren">⠿</span><input class="grow" value="${esc(w.name)}" onchange="wP(${w.id},{name:this.value})" aria-label="Name"><button class="small" ${ix===0?'disabled':''} onclick="moveSort('wache',${w.id},-1)" title="nach oben">▲</button><button class="small" ${ix===arr.length-1?'disabled':''} onclick="moveSort('wache',${w.id},1)" title="nach unten">▼</button><button class="small" onclick="delW(${w.id})" title="Wache löschen">✕</button></div>`).join('')}
   <p><input id="nw" placeholder="Neue Wache" style="max-width:300px;display:inline-block"> <button onclick="addW()">Hinzufügen</button></p></div>`;
}
function vKat(){
  return `<div class="card"><h2 style="margin-top:0">Artikel-Kategorien</h2><p class="muted">Die Kategorie bestimmt, auf welcher Nachfüllliste ein Artikel erscheint. Die Listen (Name, Entnahmeort, Bestelltitel) pflegst du unter <a href="#nachl" onclick="go('nachl');return false">Nachfülllisten</a>. Eine Umbenennung der Kategorie gilt für alle Artikel. Mit ▲▼ legst du die Reihenfolge in Auswahl und Filtern fest.</p>
   <div class="lrow muted" style="font-size:.85em"><span class="grip" style="visibility:hidden">⠿</span><span class="grow">Kategorie</span><span style="width:230px">Nachfüllliste (Entnahme)</span><span class="num">Artikel</span><span style="width:124px;text-align:center">Ordnen / Löschen</span></div>
   ${A.kategorien.map((k,ix,arr)=>`<div class="lrow" data-sort="kategorie" data-group="" data-id="${k.id}"><span class="grip" title="Ziehen zum Sortieren">⠿</span><input class="grow" value="${esc(k.name)}" onchange="katP(${k.id},{name:this.value})" aria-label="Name"><select style="max-width:230px" onchange="katP(${k.id},{liste:this.value})" aria-label="Nachfüllliste">${A.nachlisten.map(l=>`<option value="${esc(l.name)}" ${k.liste===l.name?'selected':''}>${esc(l.name)}${l.entnahme?' ('+esc(l.entnahme)+')':''}</option>`).join('')}</select><span class="muted num">${k.n} Artikel</span><button class="small" ${ix===0?'disabled':''} onclick="moveSort('kategorie',${k.id},-1)" title="nach oben">▲</button><button class="small" ${ix===arr.length-1?'disabled':''} onclick="moveSort('kategorie',${k.id},1)" title="nach unten">▼</button><button class="small" onclick="katDel(${k.id})" title="Kategorie löschen">✕</button></div>`).join('')}
   <p><input id="nk" placeholder="Neue Kategorie" style="max-width:260px;display:inline-block"> <button onclick="katAdd()">Hinzufügen</button></p></div>`;
}
function vNachl(){
  return `<div class="card"><h2 style="margin-top:0">Nachfülllisten</h2><p class="muted">Beim Nachfüllen eines Checks und in der Bestellung wird jede Liste getrennt geführt. <b>Entnahme aus</b> sagt, wo das Material geholt wird. Der <b>Titel der Bestellung</b> steht als Überschrift auf der Bestellseite und beim „Als Text kopieren“. Welche Kategorie zu welcher Liste gehört, stellst du unter Kategorien ein.</p>
   <div class="lrow muted" style="font-size:.85em"><span class="grip" style="visibility:hidden">⠿</span><span style="width:160px">Name der Liste</span><span style="width:150px">Entnahme aus</span><span style="width:200px">E-Mail an (Resteliste)</span><span class="grow">Titel der Bestellung</span><span class="num">Kategorien</span><span style="width:124px;text-align:center">Ordnen / Löschen</span></div>
   ${A.nachlisten.map((l,ix,arr)=>`<div class="lrow" data-sort="nachliste" data-group="" data-id="${l.id}"><span class="grip" title="Ziehen zum Sortieren">⠿</span><input style="width:160px" value="${esc(l.name)}" onchange="nlP(${l.id},{name:this.value})" aria-label="Name"><input style="width:150px" value="${esc(l.entnahme)}" placeholder="z. B. Materiallager" onchange="nlP(${l.id},{entnahme:this.value})" aria-label="Entnahme aus"><input style="width:200px" value="${esc(l.mail_an||'')}" placeholder="name@domain.de; weitere" onchange="nlP(${l.id},{mail_an:this.value})" aria-label="E-Mail-Empfänger"><input class="grow" value="${esc(l.titel)}" onchange="nlP(${l.id},{titel:this.value})" aria-label="Titel der Bestellung"><span class="muted num">${l.n}</span><button class="small" ${ix===0?'disabled':''} onclick="moveSort('nachliste',${l.id},-1)" title="nach oben">▲</button><button class="small" ${ix===arr.length-1?'disabled':''} onclick="moveSort('nachliste',${l.id},1)" title="nach unten">▼</button><button class="small" onclick="nlDel(${l.id})" title="Liste löschen">✕</button></div>`).join('')}
   <div class="bar" style="margin-top:12px"><input id="nl_n" placeholder="Neue Liste, z. B. Sauerstofflager" style="max-width:260px"><input id="nl_e" placeholder="Entnahme aus" style="max-width:200px"><button onclick="nlAdd()">Hinzufügen</button></div></div>`;
}
const nlP=(id,p)=>wrap(api('/api/admin/nachliste/'+id,p,'PATCH'));
function nlDel(id){if(confirm('Nachfüllliste löschen?'))wrap(api('/api/admin/nachliste/'+id,undefined,'DELETE'));}
function nlAdd(){const n=($('#nl_n').value||'').trim();if(!n)return alert('Bitte einen Namen angeben.');wrap(api('/api/admin/nachliste',{name:n,entnahme:$('#nl_e').value}));}
function vSys(){
  return `<div class="card"><h2 style="margin-top:0">Verfallsvorlauf Monatscheck</h2><label>Monate (0 = nur laufender Monat, 1 = auch Folgemonat)</label>
   <input type="number" min="0" max="6" value="${A.verfall_vorlauf}" style="max-width:120px" onchange="api('/api/admin/setting',{key:'verfall_vorlauf',value:this.value}).then(()=>toast('Gespeichert'))">
   <p class="muted" style="margin-bottom:0">Gilt für den <b>Monatscheck</b>.</p></div>
   <div class="card"><h2 style="margin-top:0">Verfallsvorlauf Quartalscheck</h2><label>Monate (3 = Artikel, die in den nächsten drei Monaten ablaufen, werden als „abgelaufen“ erfasst)</label>
   <input type="number" min="0" max="12" value="${A.verfall_vorlauf_quartal}" style="max-width:120px" onchange="api('/api/admin/setting',{key:'verfall_vorlauf_quartal',value:this.value}).then(()=>toast('Gespeichert'))"></div>
   ${smtpCard()}
   <div class="card"><h2 style="margin-top:0">Alle Artikel entfernen</h2><p class="muted">Entfernt alle Artikel samt Soll-Mengen aus sämtlichen Baureihen. Behältnisse, Baureihen, Fahrzeuge, Kategorien und Wachen bleiben erhalten. Bereits erfasste Checks bleiben lesbar.</p>
   <button class="btn" style="background:#b3261e;color:#fff" onclick="delAllArt()">Alle Artikel entfernen …</button></div>`;
}

function smtpCard(){
  const m=A.smtp;if(!m)return '<div class="card"><h2 style="margin-top:0">E-Mail-Versand (SMTP)</h2><p class="muted" style="margin-bottom:0">Nur für Administratoren sichtbar.</p></div>';
  return `<div class="card"><h2 style="margin-top:0">E-Mail-Versand (SMTP)</h2>
   <p class="muted">Damit sendet die App die Resteliste als PDF an die Empfänger der Nachfüllliste (Konfiguration › Nachfülllisten). Das Passwort wird in der Datenbank der App gespeichert.</p>
   <div class="lrow"><span style="width:150px">Server</span><input id="sm_h" class="grow" value="${esc(m.host)}" placeholder="z. B. smtp.office365.com"></div>
   <div class="lrow"><span style="width:150px">Port</span><input id="sm_p" type="number" style="width:110px" value="${esc(m.port)}"><select id="sm_s" style="width:320px"><option value="starttls" ${m.sec==='starttls'?'selected':''}>STARTTLS (meist Port 587)</option><option value="ssl" ${m.sec==='ssl'?'selected':''}>SSL/TLS (meist Port 465)</option><option value="none" ${m.sec==='none'?'selected':''}>Unverschlüsselt (nur internes Relay)</option></select></div>
   <div class="lrow"><span style="width:150px">Benutzername</span><input id="sm_u" class="grow" value="${esc(m.user)}" placeholder="leer = ohne Anmeldung" autocomplete="off"></div>
   <div class="lrow"><span style="width:150px">Passwort</span><input id="sm_w" type="password" class="grow" placeholder="${m.pw_gesetzt?'gespeichert – leer lassen, um es zu behalten':'Passwort'}" autocomplete="new-password"></div>
   <div class="lrow"><span style="width:150px">Absenderadresse</span><input id="sm_v" class="grow" value="${esc(m.von)}" placeholder="z. B. fahrzeugcheck@domain.de"></div>
   <div class="lrow"><span style="width:150px">Absendername</span><input id="sm_n" class="grow" value="${esc(m.name)}"></div>
   <div class="bar" style="margin-top:12px"><button class="pri" onclick="smtpSave()">Speichern</button>${m.pw_gesetzt?'<button onclick="smtpSave(true)">Passwort entfernen</button>':''}</div>
   <h3>Testmail</h3><div class="bar"><input id="sm_t" style="max-width:300px" placeholder="Empfängeradresse" value=""><button onclick="smtpTest()">Testmail senden</button></div></div>`;
}
function smtpSave(clr){return wrap(api('/api/admin/smtp',{host:$('#sm_h').value,port:$('#sm_p').value,sec:$('#sm_s').value,user:$('#sm_u').value,pw:$('#sm_w').value,pw_clear:!!clr,von:$('#sm_v').value,name:$('#sm_n').value}));}
async function smtpTest(){const a=($('#sm_t').value||'').trim();if(!a)return alert('Bitte eine Empfängeradresse eingeben.');
  try{await api('/api/admin/smtp',{host:$('#sm_h').value,port:$('#sm_p').value,sec:$('#sm_s').value,user:$('#sm_u').value,pw:$('#sm_w').value,von:$('#sm_v').value,name:$('#sm_n').value});await api('/api/admin/smtp-test',{an:a});alert('Testmail wurde gesendet an '+a+'.');await reload();}catch(e){alert(e.message);}}

/* ---------------- Aktionen ---------------- */
async function delAllArt(){const t=prompt('Alle Artikel werden entfernt. Zur Bestätigung bitte exakt eingeben:\\nALLE ARTIKEL ENTFERNEN');if(t===null)return;wrap(api('/api/admin/artikel-alle-entfernen',{bestaetigung:t}));}
const ok=()=>toast('Gespeichert');
async function wrap(p){try{await p;ok();await reload();}catch(e){alert(e.message);await reload();}}
async function reload(){const y=window.scrollY,l=document.querySelector('.list'),ls=l?l.scrollTop:0;A=await api('/api/admin');if(ME.rolle==='admin')A.users=await api('/api/admin/benutzer');derive();render();window.scrollTo(0,y);const l2=document.querySelector('.list');if(l2)l2.scrollTop=ls;}
const aPatch=(id,p)=>wrap(api('/api/admin/artikel/'+id,p,'PATCH'));
const iPatch=(id,p)=>wrap(api('/api/admin/item/'+id,p,'PATCH'));
const cPatch=(id,p)=>wrap(api('/api/admin/container/'+id,p,'PATCH'));
const tpl=(id,k,v)=>wrap(api('/api/admin/template/'+id,{[k]:v},'PATCH'));
async function fzDel(id){if(await askYN('Prüfpunkt löschen?<br><span class="muted" style="font-size:14px">Bereits erfasste Checks bleiben erhalten.</span>','Ja, löschen'))wrap(api('/api/admin/item/'+id,undefined,'DELETE'));}
async function iDel(id){if(confirm('Diesen Ort aus der Soll-Liste entfernen? Bereits erfasste Checks bleiben erhalten.'))wrap(api('/api/admin/item/'+id,undefined,'DELETE'));}
async function aDel(id){const a=A.arts[id];if(confirm('„'+a.name+'“ aus allen '+a.items.length+' Orten entfernen? Bereits erfasste Checks bleiben erhalten.')){selA=null;wrap(api('/api/admin/artikel/'+id,undefined,'DELETE'));}}
async function merge(id){const to=$('#mrg').value;if(!to)return alert('Bitte Zielartikel wählen.');const a=A.arts[id],b=A.arts[to];
  if(confirm('„'+a.name+'“ mit „'+b.name+'“ zusammenführen? Alle Orte von „'+a.name+'“ gehören dann zu „'+b.name+'“.')){selA=+to;wrap(api('/api/admin/artikel/'+id+'/merge',{into:to}));}}
function addPlace(aid,tid){const a=A.arts[aid];wrap(api('/api/admin/item',{container_id:$('#addc_'+tid).value,name:a.name,soll:$('#adds_'+tid).value}));}
async function applyAll(aid){
  const a=A.arts[aid],src=a.items[0],sc=A.cmap[src.container_id],ok=[],miss=[];
  try{
    for(const t of A.templates){
      if(a.items.some(i=>i.template_id===t.template.id))continue;
      const cs=t.containers.filter(c=>!isFzPr(c));
      let m=cs.filter(c=>c.pfad===sc.pfad);if(m.length!==1)m=cs.filter(c=>c.name===sc.name);
      if(m.length===1){await api('/api/admin/item',{container_id:m[0].id,name:a.name,soll:src.soll,pruefart:src.pruefart,verfall:src.verfall});ok.push(t.template.name);}
      else miss.push(t.template.name);}
  }catch(e){alert(e.message);}
  await reload();
  alert((ok.length?'Aufgenommen in: '+ok.join(', ')+'.':'Nichts aufgenommen.')+(miss.length?'\\nKein passendes Behältnis (bitte selbst zuordnen) in: '+miss.join(', ')+'.':''));
}
function addToC(cid){const n=$('#nn').value.trim();if(!n)return;wrap(api('/api/admin/item',{container_id:cid,name:n,soll:$('#ns').value}));}
function typMove(k,d){const o=Object.keys(A.typen),i=o.indexOf(k),j=i+d;if(j<0||j>=o.length)return;[o[i],o[j]]=[o[j],o[i]];wrap(api('/api/admin/fahrzeugtyp-reihenfolge',{order:o}));}
/* Sortieren per Maus: Griff ⠿ ziehen, innerhalb derselben Gruppe (data-sort + data-group) */
let DR=null;
document.addEventListener('mousedown',e=>{const g=e.target.closest&&e.target.closest('.grip');if(g){const r=g.closest('[data-sort]');if(r)r.draggable=true;}});
document.addEventListener('dragstart',e=>{const r=e.target.closest&&e.target.closest('[data-sort]');if(!r||!r.draggable)return;DR=r;r.classList.add('dragging');e.dataTransfer.effectAllowed='move';try{e.dataTransfer.setData('text/plain',r.dataset.id);}catch(x){}});
function dropClear(){document.querySelectorAll('.drop-before,.drop-after,.drop-into').forEach(x=>x.classList.remove('drop-before','drop-after','drop-into'));}
function isDescOf(tid,did){let x=A.cmap[tid];while(x){if(x.id===did)return true;x=x.parent_id?A.cmap[x.parent_id]:null;}return false;}
function dropZone(t,e){const b=t.getBoundingClientRect(),y=(e.clientY-b.top)/b.height;return y<.28?'before':y>.72?'after':'into';}
document.addEventListener('dragover',e=>{if(!DR)return;const t=e.target.closest&&e.target.closest('[data-sort]');if(DR.dataset.sort==='container'&&t&&t!==DR&&t.dataset.sort==='container'){if(isDescOf(+t.dataset.id,+DR.dataset.id))return;e.preventDefault();dropClear();const z=dropZone(t,e);t.classList.add('drop-'+z);return;}if(!t||t===DR||t.dataset.sort!==DR.dataset.sort||t.dataset.group!==DR.dataset.group)return;e.preventDefault();dropClear();const b=t.getBoundingClientRect();t.classList.add(e.clientY>b.top+b.height/2?'drop-after':'drop-before');});
document.addEventListener('dragend',()=>{if(DR){DR.classList.remove('dragging');DR.draggable=false;}DR=null;dropClear();});
document.addEventListener('drop',e=>{
  if(!DR)return;const t=e.target.closest&&e.target.closest('[data-sort]');
  if(DR.dataset.sort==='container'&&t&&t!==DR&&t.dataset.sort==='container'){
    e.preventDefault();if(isDescOf(+t.dataset.id,+DR.dataset.id))return;
    const zone=t.classList.contains('drop-into')?'into':t.classList.contains('drop-after')?'after':'before';
    const did=+DR.dataset.id,tid=+t.dataset.id;DR.classList.remove('dragging');DR.draggable=false;DR=null;dropClear();
    relocate(did,tid,zone);return;}
  if(!t||t===DR||t.dataset.sort!==DR.dataset.sort||t.dataset.group!==DR.dataset.group)return;e.preventDefault();
  const what=DR.dataset.sort,grp=DR.dataset.group,after=t.classList.contains('drop-after');
  const ids=[...document.querySelectorAll('[data-sort="'+what+'"][data-group="'+grp+'"]')].map(x=>x.dataset.id).filter(x=>x!==DR.dataset.id);
  const at=ids.indexOf(t.dataset.id)+(after?1:0);ids.splice(at,0,DR.dataset.id);
  DR.classList.remove('dragging');DR.draggable=false;DR=null;dropClear();
  const conv=what==='typ'?ids:ids.map(Number);
  const url=what==='container'?'/api/admin/container-reihenfolge':what==='item'?'/api/admin/item-reihenfolge':'/api/admin/'+(what==='typ'?'fahrzeugtyp':what)+'-reihenfolge';
  wrap(api(url,{order:conv}));
});
function askYN(msg,yes){return new Promise(res=>{const bg=document.createElement('div');bg.className='dlg-bg';
  bg.innerHTML='<div class="dlg" role="dialog" aria-modal="true"><p>'+msg+'</p><div class="bar"><button class="small" id="dl_no">Abbrechen</button><button id="dl_yes">'+(yes||'Ja')+'</button></div></div>';
  const done=v=>{document.removeEventListener('keydown',kd,true);bg.remove();res(v);};
  const kd=ev=>{if(ev.key==='Escape'){ev.stopPropagation();done(false);}};
  document.addEventListener('keydown',kd,true);
  bg.querySelector('#dl_yes').onclick=()=>done(true);bg.querySelector('#dl_no').onclick=()=>done(false);
  bg.onclick=ev=>{if(ev.target===bg)done(false);};
  document.body.appendChild(bg);bg.querySelector('#dl_no').focus();});}
async function relocate(did,tid,zone){
  const d=A.cmap[did],t=A.cmap[tid];if(!d||!t)return;
  let par,before=null;
  if(zone==='into'){par=t.id;}
  else{par=t.parent_id||null;
    const sib=Object.values(A.cmap).filter(c=>c.template_id===t.template_id&&(c.parent_id||null)===par&&c.id!==did).sort((a,b)=>a.sort-b.sort||a.id-b.id);
    const ix=sib.findIndex(c=>c.id===t.id);before=zone==='before'?t.id:(sib[ix+1]?sib[ix+1].id:null);}
  if((d.parent_id||null)!==(par||null)){
    const von=d.parent_id&&A.cmap[d.parent_id]?'„'+esc(A.cmap[d.parent_id].name)+'“':'der obersten Ebene',nach=par?'„'+esc(A.cmap[par].name)+'“':'die oberste Ebene';
    const ok=await askYN('<b>„'+esc(d.name)+'“</b> von '+von+' nach '+nach+' verschieben?<br><span class="muted" style="font-size:14px">Enthaltene Positionen und Unterfächer wandern mit.</span>','Ja, verschieben');
    if(!ok)return;}
  wrap(api('/api/admin/container/'+did+'/verschieben',{parent_id:par,before_id:before}));
}
function contPath(c){const p=[];let x=c;while(x){p.unshift(x.name);x=x.parent_id?A.cmap[x.parent_id]:null;}return p.join(' › ');}
function subIds(id){const s=new Set([id]);let ch=true;while(ch){ch=false;for(const c of Object.values(A.cmap))if(c.parent_id&&s.has(c.parent_id)&&!s.has(c.id)){s.add(c.id);ch=true;}}return s;}
function nonFz(c){let x=c;while(x.parent_id&&A.cmap[x.parent_id])x=A.cmap[x.parent_id];return x.art!=='Fahrzeugprüfung';}
function parentOpts(tid){return '<option value="">(oberste Ebene)</option>'+(A.templates.find(t=>t.template.id===tid)||{containers:[]}).containers.filter(nonFz).map(c=>({c,p:contPath(c)})).sort((a,b)=>a.p.localeCompare(b.p,'de')).map(x=>`<option value="${x.c.id}">${esc(x.p)}</option>`).join('');}
function copyDlg(cid,preT){
  const c=A.cmap[cid];if(!c)return;const bg=document.createElement('div');bg.className='dlg-bg';
  const t0=preT||c.template_id;
  bg.innerHTML='<div class="dlg" role="dialog" aria-modal="true"><p><b>„'+esc(c.name)+'“</b> kopieren</p>'
   +'<label>In Baureihe</label><select id="cp_t">'+A.templates.map(t=>`<option value="${t.template.id}" ${t.template.id===t0?'selected':''}>${esc(t.template.name)}</option>`).join('')+'</select>'
   +'<label>Unter Behältnis</label><select id="cp_p"></select>'
   +'<p class="muted" style="font-size:14px;margin:10px 0 16px">Unterfächer und Positionen (Artikel, Soll, Prüfart …) werden mitkopiert. Die Kopie ist danach unabhängig vom Original.</p>'
   +'<div class="bar"><button class="small" id="dl_no">Abbrechen</button><button id="dl_yes">Kopieren</button></div></div>';
  const done=()=>{document.removeEventListener('keydown',kd,true);bg.remove();};
  const kd=ev=>{if(ev.key==='Escape'){ev.stopPropagation();done();}};
  document.addEventListener('keydown',kd,true);
  document.body.appendChild(bg);
  const st=bg.querySelector('#cp_t'),sp=bg.querySelector('#cp_p');
  const fill=()=>{sp.innerHTML=parentOpts(+st.value);};fill();st.onchange=fill;
  bg.querySelector('#dl_no').onclick=done;bg.onclick=ev=>{if(ev.target===bg)done();};
  bg.querySelector('#dl_yes').onclick=async()=>{
    try{const r=await api('/api/admin/container/'+cid+'/kopieren',{template_id:+st.value,parent_id:sp.value?+sp.value:null});
      done();selT=+st.value;selC=r.id;toast('Kopiert ('+r.positionen+' Positionen)');await reload();if(tab==='behaelter'||tab==='geraete'){tab=tab;render();}}
    catch(e){alert(e.message);}};
  bg.querySelector('#dl_no').focus();}
function vGeraete(){
  const L=Object.values(A.arts).filter(a=>a.geraet).sort((x,y)=>x.name.localeCompare(y.name,'de')),TT=A.templates;
  const tys=t=>t.template.typen.split(',');
  let h=`<h2 style="margin-top:0">Geräte</h2><p class="muted">Medizingeräte sind Artikel mit der Markierung „Medizingerät“ (unter „Artikel“ je Artikel einstellbar). Die Spalten zeigen die Fahrzeugtypen je Baureihe; gilt ein Gerät für alle Typen einer Baureihe, steht es über deren ganze Breite. Fehlt ein Gerät, nimmst du es mit „+ platzieren“ auf (auch nur für einen Typ); liegt es woanders in einem eigenen Behältnis mit gleichem Namen, kannst du dieses samt Inhalt kopieren.</p>
   <div class="bar"><input id="ng_name" placeholder="Neues Gerät, z. B. Corpuls3" style="flex:1;min-width:180px"><select id="ng_k">${KATS.map(k=>`<option>${esc(k)}</option>`).join('')}</select><button onclick="addGeraet()">+ Gerät anlegen</button></div>`;
  if(!L.length)return h+'<div class="empty">Noch keine Geräte. Lege oben eines an oder stelle unter „Artikel“ bei einem Artikel „Medizingerät: ja“ ein.</div>';
  h+=`<div class="bar"><label style="display:inline-flex;gap:6px;align-items:center;margin:0;color:var(--ink);font-size:15px"><input type="checkbox" style="width:20px;min-height:0" ${fLuecke?'checked':''} onchange="fLuecke=this.checked;render()">Nur Lücken zeigen (Geräte, die in mindestens einer Baureihe fehlen)</label></div>`;
  h+=`<div style="overflow-x:auto"><table class="ptab"><thead><tr><th rowspan="2">Gerät</th>${TT.map(t=>`<th colspan="${tys(t).length}" style="border-left:3px solid ${colOf(t.template.id)};border-top:5px solid ${colOf(t.template.id)}">${esc(t.template.name)}</th>`).join('')}</tr><tr>${TT.map(t=>tys(t).map((ty,k)=>`<th class="muted" style="font-weight:400;${k===0?'border-left:3px solid '+colOf(t.template.id):''}">${esc(TL[ty]||ty)}</th>`).join('')).join('')}</tr></thead><tbody>`;
  const lueck=a=>TT.some(t=>tys(t).some(x=>!a.items.some(i=>i.template_id===t.template.id&&typesOf(i).includes(x))));
  for(const a of L.filter(a=>!fLuecke||lueck(a))){
    h+=`<tr><td><b>${esc(a.name)}</b></td>`;
    for(const t of TT){
      const ty=tys(t),per=ty.map(x=>a.items.filter(i=>i.template_id===t.template.id&&typesOf(i).includes(x)));
      const same=per.every(p=>p.map(i=>i.id).join()===per[0].map(i=>i.id).join());
      let firstC=true;
      const cell=(its,span,typ)=>`<td colspan="${span}" style="${(()=>{const f=firstC;firstC=false;return f?'border-left:3px solid '+colOf(t.template.id):'border-left:1px solid var(--line)';})()}">`+(its.length?its.map(i=>{const c=A.cmap[i.container_id];return `<div><a href="#" onclick="selA=${a.id};go('artikel');return false">✓ ${esc(c?c.pfad:'?')}</a> <span class="muted">${i.pruefart}</span></div>`;}).join('')
        :`<button class="small" onclick="placeDlg(${a.id},${t.template.id},${typ?`'${typ}'`:'null'})">+ platzieren</button>`)+'</td>';
      if(same)h+=cell(per[0],ty.length,null);
      else ty.forEach((x,k)=>{h+=cell(per[k],1,x);});}
    h+='</tr>';}
  return h+'</tbody></table></div>';}
function addGeraet(){const n=$('#ng_name').value.trim();if(!n)return alert('Bitte einen Namen angeben.');
  api('/api/admin/artikel',{name:n,kategorie:$('#ng_k').value,geraet:1}).then(async()=>{toast('Gespeichert');await reload();}).catch(e=>alert(e.message));}
function placeDlg(aid,tid,typ){
  const a=A.arts[aid],t=A.templates.find(x=>x.template.id===tid);if(!a||!t)return;
  const src=a.items[0],srcC=src?A.cmap[src.container_id]:null;
  const nm=x=>(x||'').trim().toLowerCase();
  const own=a.items.map(i=>A.cmap[i.container_id]).find(c=>c&&nm(c.name)===nm(a.name)&&c.template_id!==tid&&nonFz(c));
  const hasC=t.containers.some(c=>nm(c.name)===nm(a.name));
  const opts=treeConts(tid).filter(c=>!isFzPr(c)).map(c=>({c,p:contPath(c)}));
  const bg=document.createElement('div');bg.className='dlg-bg';
  const pre=(srcC&&opts.find(o=>o.c.name===srcC.name))||opts[0];
  bg.innerHTML='<div class="dlg" role="dialog" aria-modal="true"><p><b>„'+esc(a.name)+'“</b> in <b>'+esc(t.template.name)+'</b> aufnehmen</p>'
   +(opts.length?'<label>Behältnis</label><select id="pl_c">'+opts.map(o=>`<option value="${o.c.id}" ${pre&&pre.c.id===o.c.id?'selected':''}>${esc(o.p)}</option>`).join('')+'</select>'
     +'<label>Soll</label><input id="pl_s" type="number" min="0" value="'+(src&&src.soll!=null?src.soll:'')+'">'
     +(t.template.typen.split(',').length>1?'<label>Gilt für</label><span class="gchips" id="pl_g">'+t.template.typen.split(',').map(x=>`<button type="button" class="gchip ${x===typ?'on':''}" data-t="${x}" onclick="this.classList.toggle('on')">${esc(TL[x]||x)}</button>`).join('')+'</span>':'')
     :'<p class="muted">In dieser Baureihe gibt es noch keine Behältnisse.</p>')
   +(own&&!hasC?'<p class="muted" style="font-size:14px;margin:12px 0 0">Tipp: In „'+esc(A.tname[own.template_id])+'“ liegt das Gerät im Behältnis <b>„'+esc(own.name)+'“</b>. Das lässt sich samt Inhalt kopieren.</p>':'')
   +'<div class="bar" style="margin-top:16px"><button class="small" id="dl_no">Abbrechen</button>'+(own&&!hasC?'<button class="small" id="dl_cp">Behältnis samt Inhalt kopieren …</button>':'')+(opts.length?'<button id="dl_yes">Aufnehmen</button>':'')+'</div></div>';
  const done=()=>{document.removeEventListener('keydown',kd,true);bg.remove();};
  const kd=ev=>{if(ev.key==='Escape'){ev.stopPropagation();done();}};
  document.addEventListener('keydown',kd,true);document.body.appendChild(bg);
  bg.querySelector('#dl_no').onclick=done;bg.onclick=ev=>{if(ev.target===bg)done();};
  const cp=bg.querySelector('#dl_cp');if(cp)cp.onclick=()=>{done();copyDlg(own.id,tid);};
  const yes=bg.querySelector('#dl_yes');if(yes)yes.onclick=async()=>{
    try{await api('/api/admin/item',{container_id:bg.querySelector('#pl_c').value,name:a.name,soll:bg.querySelector('#pl_s').value,
      pruefart:src?src.pruefart:undefined,verfall:src?src.verfall:undefined,gueltig:bg.querySelector('#pl_g')?([...bg.querySelectorAll('#pl_g .gchip.on')].map(b=>b.dataset.t).join(',')||undefined):undefined});done();toast('Aufgenommen');await reload();}
    catch(e){alert(e.message);}};
  bg.querySelector('#dl_no').focus();}
function giltCont(c,T){
  const ty=T.template.typen.split(',');
  const s=subIds(c.id),its=T.items.filter(i=>s.has(i.container_id));
  const set=new Set(its.map(i=>i.gueltig)),cur=set.size===1?[...set][0]:(set.size?'gemischt':'alle');
  const body=cur==='gemischt'
    ?`<span class="gchips">${ty.map(x=>`<button type="button" class="gchip" onclick="setGiltCont(${c.id},'${x}')">${esc(TL[x]||x)}</button>`).join('')}</span><span class="muted" style="font-size:12px;margin-left:6px">gemischt – je Position eingestellt. Klick setzt alle Positionen.</span>`
    :giltChips(cur,ty,(x,sel)=>`giltContTg(${c.id},'${x}')`);
  return `<div style="grid-column:1/-1"><label>Gilt für (alle Positionen in diesem Behältnis${its.length?', '+its.length:''}) ${hi('gilt')}</label>${body}</div>`;}
function giltContTg(cid,x){const T=A.templates.find(t=>t.template.id===A.cmap[cid].template_id)||A.gemT,ty=T.template.typen.split(','),s=subIds(cid),its=T.items.filter(i=>s.has(i.container_id));
  const set=new Set(its.map(i=>i.gueltig)),cur=set.size===1?[...set][0]:'alle',sel=cur==='alle'?ty:cur.split(',');const n=giltNext(sel,x,ty);if(!n)return;setGiltCont(cid,n.join(','));}
async function setGiltCont(cid,v){
  const T=A.templates.find(t=>t.template.id===A.cmap[cid].template_id)||A.gemT,s=subIds(cid),its=T.items.filter(i=>s.has(i.container_id));
  const mixed=new Set(its.map(i=>i.gueltig)).size>1;
  if(mixed&&!await askYN('Die Positionen in <b>„'+esc(A.cmap[cid].name)+'“</b> sind unterschiedlich eingestellt. Alle '+its.length+' Positionen (inkl. Unterfächer) auf <b>'+(v==='alle'?'alle Typen':'nur '+esc(v.split(',').map(x=>TL[x]||x).join(' + ')))+'</b> setzen?','Ja, setzen')){render();return;}
  wrap(api('/api/admin/container/'+cid+'/gilt',{gueltig:v}));}
function moveSort(what,id,d){const list=what==='wache'?A.wachen:what==='nachliste'?A.nachlisten:A.kategorien,o=list.map(x=>x.id),i=o.indexOf(id),j=i+d;if(j<0||j>=o.length)return;[o[i],o[j]]=[o[j],o[i]];wrap(api('/api/admin/'+what+'-reihenfolge',{order:o}));}
const wP=(id,p)=>wrap(api('/api/admin/wache/'+id,p,'PATCH'));
const typP=(k,p)=>wrap(api('/api/admin/fahrzeugtyp/'+k,p,'PATCH'));
async function addW(){await api('/api/admin/wache',{name:$('#nw').value});reload();}
async function delW(id){try{await api('/api/admin/wache/'+id,undefined,'DELETE');reload();}catch(e){alert(e.message);}}
load();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

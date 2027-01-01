CSS = """
<style>
:root{--bg:#f4f5f7;--card:#fff;--ink:#1b1f24;--mut:#5f6b7a;--line:#d9dee5;--red:#c8102e;--ok:#1f8a4c;--okbg:#e6f4ec;--bad:#b3261e;--badbg:#fdecea;--warn:#8a5a00;--warnbg:#fff4d6;--blue:#1f5fbf}
*{box-sizing:border-box}
body{margin:0;font:18px/1.35 system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink)}
header.top{background:var(--red);color:#fff;padding:10px 16px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
header.top a{color:#fff;text-decoration:none;font-weight:600}
header.top .sp{flex:1}
.um{position:relative}.um>button{background:transparent;border:0;color:#fff;display:flex;align-items:center;gap:9px;padding:3px 8px 3px 3px;border-radius:999px;cursor:pointer;min-height:0;font:inherit}
.um>button:hover,.um>button.on{background:rgba(255,255,255,.18)}
.av{width:34px;height:34px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;color:#fff;background:#8a1b2c;border:2px solid rgba(255,255,255,.85);object-fit:cover;flex:none}
.um .nm{font-weight:600}.um .car{font-size:11px;opacity:.85}
.umm{position:absolute;right:0;top:calc(100% + 8px);min-width:250px;background:#fff;color:var(--ink);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.18);z-index:20;overflow:hidden}
.umm .hd{display:flex;gap:12px;align-items:center;padding:14px;border-bottom:1px solid var(--line)}.umm .hd .av{width:44px;height:44px;font-size:17px;border-color:var(--line)}
.umm .av{color:#fff}.umm .hd b{display:block}.umm .hd span{font-size:13px;color:var(--mut)}
.umm a{display:block;padding:11px 16px;color:var(--ink)!important;font-weight:500!important}.umm a:hover{background:#f3f4f6}
@media(max-width:600px){.um .nm{display:none}}
main{max-width:1100px;margin:0 auto;padding:14px}
h1{font-size:22px;margin:6px 0 12px}.ckhead{padding:2px 0 2px 12px;margin:0 0 10px}.ckhead h1{font-size:26px;margin:4px 0 4px}.bchip{display:inline-flex;align-items:center;gap:5px;padding:1px 8px;border:1px solid var(--line);border-radius:12px;background:#fff;font-size:13px;color:var(--ink)}.bchip i{width:10px;height:10px;border-radius:50%;display:inline-block}h2{font-size:19px;margin:18px 0 8px}h3{font-size:16px;margin:14px 0 6px;color:var(--mut);font-weight:600}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:14px}
label{display:block;font-size:14px;color:var(--mut);margin:10px 0 4px}
input,select,textarea,button{font:inherit}
input,select,textarea{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;min-height:46px}
button{min-height:46px;padding:8px 16px;border-radius:10px;border:1px solid var(--line);background:#fff;cursor:pointer;font-weight:600}
button.pri{background:var(--red);color:#fff;border-color:var(--red)}
button.good{background:var(--ok);color:#fff;border-color:var(--ok)}
button.bad{background:var(--bad);color:#fff;border-color:var(--bad)}
.print-only{display:none}@media print{.print-only{display:inline}}
button.sel{outline:3px solid var(--blue)}
button.small{min-height:34px;padding:4px 10px;font-size:15px}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.muted{color:var(--mut);font-size:15px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.tab{border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer;font-weight:600;font-size:16px}
.tab.act{background:var(--ink);color:#fff;border-color:var(--ink)}
.tab small{font-weight:400;opacity:.8;margin-left:6px}
.tab.done{border-color:var(--ok)}
.row{display:grid;grid-template-columns:54px 1fr auto;gap:10px;align-items:center;padding:10px;border:1px solid var(--line);border-radius:10px;margin:8px 0;background:#fff}
.row.ok{background:var(--okbg);border-color:#b6dec6}.row.bad{background:var(--badbg);border-color:#f0b5b0}.row.na{background:#eee;color:var(--mut)}
.soll{font-weight:700;text-align:center;font-size:19px}
.name{font-weight:600}.hint{font-size:14px;color:var(--mut)}
.acts{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
.acts input{width:150px}
.acts input[type=date]:required:invalid{border-color:#c8102e;box-shadow:0 0 0 1px #c8102e}
.panel{grid-column:1/-1;border-top:1px dashed var(--line);padding-top:10px;display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.chips{display:flex;gap:8px;flex-wrap:wrap;grid-column:1/-1}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-size:13px;font-weight:700}
.b-ok{background:var(--okbg);color:var(--ok)}.b-bad{background:var(--badbg);color:var(--bad)}.b-warn{background:var(--warnbg);color:var(--warn)}
.bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:10px 0}
table{width:100%;border-collapse:collapse;background:#fff}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;font-size:15px;vertical-align:middle}
th{background:#eef0f3;position:sticky;top:0}
td input,td select{min-height:36px;padding:5px 8px;font-size:15px}
.toast{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#222;color:#fff;padding:10px 18px;border-radius:10px;z-index:9}
footer.ver{max-width:1100px;margin:0 auto;padding:14px;font-size:13px;color:var(--mut);text-align:center}footer.ver a{color:var(--mut)}
@media print{header.top,button,.noprint{display:none!important}body{background:#fff}.card{border:0;padding:0}}
</style>
"""

HEAD = """<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Fahrzeugcheck Rettungsdienst</title><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#c8102e">""" + CSS + """</head><body>
<script>window.ME={{ me|tojson }};</script>
<header class="top"><a href="/">Fahrzeugcheck</a><a href="/archiv">Archiv</a><a href="/fehler">Fehler</a>{% if me.rolle in ('leitung','admin') %}<a href="/bestellung">Bestellung</a><a href="/admin">Konfiguration</a>{% endif %}<span class="sp"></span><span id="who" class="muted" style="color:#fff"></span></header><main>
"""

COMMON_JS = """
const $=s=>document.querySelector(s);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
async function api(url,body,method){
  const o={method:method||(body!==undefined?'POST':'GET'),headers:{'Content-Type':'application/json'}};
  if(body!==undefined)o.body=JSON.stringify(body);
  const r=await fetch(url,o);const j=await r.json().catch(()=>({}));
  if(!r.ok)throw new Error(j.error||('Fehler '+r.status));
  return j;
}
function myName(ask){if(window.ME&&ME.name)return ME.name;let n=localStorage.getItem('rd_name')||'';
  if(!n&&ask!==false){n=(prompt('Name der Erfassungsperson:')||'').trim();if(n)localStorage.setItem('rd_name',n);}
  return n;}
function toast(t){const d=document.createElement('div');d.className='toast';d.textContent=t;document.body.appendChild(d);setTimeout(()=>d.remove(),3500);}
function avHtml(cls){const ini=(ME.name||'?').split(/\\s+/).filter(Boolean).map(x=>x[0]).slice(0,2).join('').toUpperCase();
  let h=0;for(const c of ME.name||'')h=(h*31+c.charCodeAt(0))%360;
  return ME.foto?`<img class="av ${cls||''}" src="/api/me/foto" alt="">`:`<span class="av ${cls||''}" style="background:hsl(${h},45%,32%)">${esc(ini)}</span>`;}
function showWho(){const w=$('#who');if(!w)return;
  w.innerHTML=`<div class="um"><button id="umb" aria-haspopup="true" aria-expanded="false" onclick="umTg(event)">${avHtml()}<span class="nm">${esc(ME.name)}</span><span class="car">▾</span></button>
  <div class="umm" id="umm" hidden><div class="hd">${avHtml()}<div><b>${esc(ME.name)}</b><span>${esc(ME.rolle_name)}</span></div></div>
  <a href="/hilfe">Hilfe</a>${ME.lokal?'<a href="#" onclick="chgPw();return false">Passwort ändern</a>':''}<a href="/logout">Abmelden</a></div></div>`;}
function umTg(e){e.stopPropagation();const m=$('#umm'),b=$('#umb'),on=m.hidden;m.hidden=!on;b.classList.toggle('on',on);b.setAttribute('aria-expanded',on);}
document.addEventListener('click',e=>{const m=$('#umm');if(m&&!m.hidden&&!m.contains(e.target)){m.hidden=true;$('#umb').classList.remove('on');}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const m=$('#umm');if(m&&!m.hidden){m.hidden=true;$('#umb').classList.remove('on');}}});
async function chgPw(){const alt=prompt('Bisheriges Passwort:');if(alt==null)return;const neu=prompt('Neues Passwort (mind. 8 Zeichen):');if(neu==null)return;
  try{await api('/api/me/passwort',{alt,neu});toast('Passwort geändert');}catch(e){alert(e.message);}}
"""

HOME_PAGE = HEAD + """
<h1>Fahrzeugcheck</h1>
<div class="card"><h2 style="margin-top:0">Neuen Check starten</h2>
<div class="grid">
<div><label>Check-Art</label><select id="art"><option value="monat">Monatscheck</option><option value="quartal">Quartalscheck</option></select></div>
<div><label>Fahrzeugtyp</label><select id="typ"></select></div>
<div><label>Rufname</label><select id="rn" onchange="pickRn()"></select></div>
<div><label>KFZ-Kennzeichen</label><select id="kz"></select></div>
<div><label>Rettungswache</label><select id="wache"></select></div>
<div><label>Erfassungsperson (angemeldet)</label><input id="name" readonly></div>
</div>
<p><button class="pri" onclick="start()">Check starten</button> <span id="err" style="color:var(--bad)"></span></p>
</div>
<div class="card"><h2 style="margin-top:0">Letzte Checks <a href="/archiv" style="font-size:15px;font-weight:400;margin-left:10px">Alle Checks (Archiv) →</a></h2><div id="list" class="muted">Lade …</div></div>
{% raw %}<script>
""" + COMMON_JS + """
let S0=null;
const BN={ktw:'Regelfahrzeug',};
function fillFz(){
  const t=$('#typ').value,b=S0.bauart[t],rl=S0.rufnamen.filter(r=>r.typ===t);
  $('#rn').innerHTML=(rl.length?'<option value="">– Rufname wählen –</option>':'<option value="">Kein Rufname hinterlegt – bitte in der Konfiguration anlegen</option>')+rl.map(r=>`<option value="${r.id}">${esc(r.name)}</option>`).join('');
  const kl=S0.kennzeichen.filter(k=>k.bauart===b);
  $('#kz').innerHTML='<option value="">– Kennzeichen wählen –</option>'+kl.map(k=>{const br=S0.baureihen.find(x=>x.id===k.template_id);const multi=S0.baureihen.filter(x=>x.typen.split(',').includes(t)).length>1;return `<option value="${k.id}">${esc(k.kz)}${k.ersatz?' (Ersatzfahrzeug)':''}${br&&multi?' · '+esc(br.name):''}${!br&&multi?' · keine Baureihe':''}</option>`;}).join('');
  pickRn();
}
function pickRn(){
  const r=S0.rufnamen.find(r=>String(r.id)===$('#rn').value);
  if(r){if(r.wache_id)$('#wache').value=r.wache_id;if(r.regel_kz_id&&[...$('#kz').options].some(o=>o.value==r.regel_kz_id))$('#kz').value=r.regel_kz_id;}
}
async function init(){
  const s=await api('/api/stamm');S0=s;
  $('#typ').innerHTML=Object.entries(s.typen).map(([k,v])=>`<option value="${k}" ${s.verfuegbar.includes(k)?'':'disabled'}>${esc(v)}${s.verfuegbar.includes(k)?'':' – noch keine Soll-Liste'}</option>`).join('');
  $('#wache').innerHTML='<option value="">– bitte wählen –</option>'+s.wachen.map(w=>`<option value="${w.id}">${esc(w.name)}</option>`).join('');
  $('#typ').onchange=fillFz;fillFz();
  $('#name').value=ME.name;$('#name').readOnly=true;
  $('#list').innerHTML=s.checks.length?'<table><tr><th>Datum</th><th>Art</th><th>Fahrzeug</th><th>Wache</th><th>Mitarbeiter</th><th>Typ</th><th>Status</th><th></th></tr>'+s.checks.map(c=>`<tr><td>${esc(c.datum)}${c.alt?' <span class="badge b-warn" title="Älter als 6 Monate">⏳</span>':''}</td><td>${c.art==='quartal'?'<span class="badge b-warn">Quartal</span>':'Monat'}</td><td>${esc(c.rufname)} · ${esc(c.kennzeichen)}</td><td>${esc(c.wache)}</td><td>${esc((c.mitarbeiter||[]).join(', '))}${c.abgeschlossen_von?`<div class="hint">abgeschlossen: ${esc(c.abgeschlossen_von)}</div>`:''}</td><td>${esc((s.typen_kurz[c.typ]||c.typ))}</td><td><span class="badge ${c.status==='offen'?'b-warn':'b-ok'}">${c.status}</span></td><td><a href="/check/${c.id}">${c.status==='offen'?'weiter':'ansehen'}</a> · <a href="/check/${c.id}/nachfuellen">Nachfüllen</a>${ME.rolle==='admin'?` · <a href="#" class="noprint" style="color:#b3261e" onclick="delCheck(${c.id},'${esc(c.kennzeichen)}','${c.status}');return false">löschen</a>`:''}</td></tr>`).join('')+'</table>':'Noch keine Checks.';
  showWho();
}
async function delCheck(id,kz,st){
  const t=prompt('Check endgültig löschen?\\nAlle Ergebnisse, Auffüllungen und dazu gemeldete Fehler (inkl. QM-Haken) gehen verloren. Das lässt sich nicht rückgängig machen.\\n\\nZur Bestätigung das Kennzeichen eingeben: '+kz);
  if(t===null)return;if(t.trim().toUpperCase()!==kz.toUpperCase())return alert('Kennzeichen stimmt nicht – nichts gelöscht.');
  try{await api('/api/check/'+id,undefined,'DELETE');toast('Check gelöscht');init();}catch(e){alert(e.message);}
}
async function start(){
  const n=$('#name').value.trim();if(n)localStorage.setItem('rd_name',n);
  try{const r=await api('/api/check',{typ:$('#typ').value,rufname_id:$('#rn').value,kennzeichen_id:$('#kz').value,wache_id:$('#wache').value,art:$('#art').value,name:n});
    location.href='/check/'+r.id;}catch(e){$('#err').textContent=e.message;}
}
init();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

CHECK_PAGE = HEAD + """
<div id="app" class="muted">Lade …</div>
<script>const ID={{cid}};</script>
{% raw %}<script>
""" + COMMON_JS + """
let S=null,cur=null,open={},draft={},ML=[];
async function loadM(){try{ML=(await api('/api/check/'+ID+'/mangel')).lines;}catch(e){}}
const ST={ok:'OK',fehlt:'Fehlt',zu_wenig:'Zu wenig',abgelaufen:'Abgelaufen',defekt:'Defekt',na:'Nicht vorhanden'};
async function load(){S=await api('/api/check/'+ID);await loadFehler();await loadM();if(S.tops.length&&(!cur||!S.tops.find(t=>t.id==cur)))cur=S.tops[0].id;render();showWho();}
async function poll(){
  if(!S)return;const a=document.activeElement;if(a&&['INPUT','TEXTAREA','SELECT'].includes(a.tagName))return;
  try{const st=await api('/api/check/'+ID+'/state');S.results=st.results;S.claims=st.claims;S.status=st.status;S.check.status=st.status;await loadM();render();}catch(e){}
}
const topItems=t=>S.items.filter(i=>i.top==t);
const answered=t=>topItems(t).filter(i=>S.results[i.id]).length;
const claimOf=t=>S.claims.find(c=>c.container_id==t);
function hintLine(it,r,by){
  const h=String(it.hinweis||''),p=[];
  // interne Datenpflege-Notizen gehören nicht in den Check
  if(h&&!h.startsWith('~')&&!h.includes('aufgelöst')&&!/\\(K\\d+/.test(h))p.push(esc(h));
  if(r&&r.verfall_datum)p.push('Verfall '+esc(r.verfall_datum));
  if(r&&r.bemerkung)p.push('„'+esc(r.bemerkung)+'“');
  const b=by||'';
  return (p.length||b)?`<div class="hint">${p.join(' · ')}${b}</div>`:'';}
function row(it){
  const r=S.results[it.id],st=r?r.status:null,o=!!open[it.id],closed=S.check.status!=='offen';
  const cls='row'+(st==='ok'?' ok':st==='na'?' na':st?' bad':'');
  const d=draft[it.id]||{};
  let inl='';
  if(it.verfall)inl+=`<input type="date" id="vd${it.id}" value="${esc(r&&r.verfall_datum||'')}" title="Verfallsdatum (Pflicht, kürzestes)" ${closed?'disabled':'required'}>`;
  if(it.pruefart==='Messwert')inl+=`<input id="mw${it.id}" placeholder="Wert (bar …)" value="${esc(r&&r.messwert||'')}" ${closed?'disabled':''}>`;
  let badge='';
  if(st&&st!=='ok')badge=`<span class="badge ${st==='na'?'b-warn':'b-bad'}">${ST[st]}${r.ist!=null&&st==='zu_wenig'?' ('+r.ist+')':''}</span> `;
  const by=r&&r.bearbeiter?`<span class="hint"> · ${esc(r.bearbeiter)}</span>`:'';
  let h=`<div class="${cls}"><div class="soll">${it.soll!=null?it.soll+'×':'·'}</div><div><div class="name">${esc(it.name)} ${badge}</div>${it.groessen?`<div class="hint">Größen: ${esc(it.groessen)}${r&&r.groesse?' · betroffen: <b>'+esc(r.groesse)+'</b>':''}</div>`:''}${hintLine(it,r,by)}</div>`;
  h+=`<div class="acts">${inl}`;
  if(!closed){
    h+=`<button class="good" onclick="quickOk(${it.id})">✔ OK</button><button class="${st&&st!=='ok'&&st!=='na'?'bad':''}" onclick="toggle(${it.id})">Mangel</button>`;
  }
  h+='</div>';
  if(o&&!closed){
    const cs=d.status||(st&&st!=='ok'&&st!=='na'?st:'fehlt');
    h+=`<div class="panel"><div class="chips">${['fehlt','zu_wenig','abgelaufen','defekt'].map(k=>`<button class="${cs===k?'sel':''}" onclick="pick(${it.id},'${k}')">${ST[k]}</button>`).join('')}</div>`
      +(it.groessen?`<div style="grid-column:span 2"><label>Welche Größe(n)? (Pflicht)</label><div class="chips">${it.groessen.split(',').map(x=>x.trim()).filter(Boolean).map(x=>`<button class="${grSel(it,r).includes(x)?'sel':''}" onclick="pickGr(${it.id},this.textContent)">${esc(x)}</button>`).join('')}</div></div>`:'')
      +(cs==='zu_wenig'?`<div><label>Vorhandene Menge</label><input type="number" min="0" id="is${it.id}" value="${r&&r.ist!=null?r.ist:''}"></div>`:'')
      +(it.verfall?`<div><label>Verfallsdatum</label><input type="date" id="pv${it.id}" value="${esc(r&&r.verfall_datum||'')}"></div>`:'')
      +`<div style="grid-column:span 2"><label>Bemerkung</label><input id="bm${it.id}" value="${esc(r&&r.bemerkung||'')}"></div>`
      +`<div><label>&nbsp;</label><button class="pri" onclick="saveMangel(${it.id})">Mangel speichern</button></div></div>`;
  }
  return h+'</div>';
}
function render(){
  if(!S)return;const c=S.check,closed=c.status!=='offen';
  const total=S.items.length,done=S.items.filter(i=>S.results[i.id]).length;
  const bc=(S.template&&S.template.farbe)||'#cbd5e1';
  let h=`<div class="ckhead" style="border-left:6px solid ${bc}"><h1>${esc(c.rufname)} · ${esc(c.kennzeichen)} <span class="badge ${c.art==='quartal'?'b-warn':'b-part'}">${esc(S.art_name)}</span></h1><div class="muted">${esc(S.typen[c.typ])} · ${esc(c.wache)} · ${esc(c.datum)}${S.template?` · <span class="bchip"><i style="background:${bc}"></i>${esc(S.template.name)}</span>`:''} · Soll-Liste: ${esc(c.template_version)} · <a href="/check/${ID}/protokoll.pdf" target="_blank">Prüfprotokoll (PDF)</a></div></div>`;
  if(closed)h+=`<div class="bar"><span class="badge b-ok">Check abgeschlossen</span><a href="/check/${ID}/nachfuellen"><button class="pri">Zur Nachfüllliste</button></a><button onclick="reopen()">Wieder öffnen</button></div>`;
  if(!closed&&ML.length){const o=ML.filter(l=>l.refill_status==='offen').length;h+=`<div class="bar"><a href="/check/${ID}/nachfuellen"><button class="${o?'pri':''}">Nachfüllliste${o?' ('+o+' offen)':''}</button></a><span class="muted">${ML.length} Mängel bisher · du kannst schon während des Checks auffüllen oder als „nicht verfügbar“ melden.</span></div>`;}
  h+=`<div class="bar"><b>${done} / ${total}</b> Positionen erfasst<span class="muted">· Verfallsgrenze: ${esc(S.grenze)} (bis dahin ablaufende Artikel werden als „abgelaufen“ erfasst)</span></div><div class="tabs">`;
  h+=S.tops.map(t=>{const a=answered(t.id),n=topItems(t.id).length,cl=claimOf(t.id);
    return `<div class="tab ${cur==t.id?'act':''} ${a===n?'done':''}" onclick="cur=${t.id};render()">${esc(t.name)}<small>${a}/${n}${cl?' · '+esc(cl.bearbeiter)+(cl.state==='fertig'?' ✔':' …'):''}</small></div>`;}).join('')+'</div>';
  if(!S.tops.length){$('#app').innerHTML=h+'<div class="card empty">In der Soll-Liste dieser Baureihe sind noch keine Artikel für diesen Fahrzeugtyp hinterlegt.</div>';return;}
  const t=S.tops.find(x=>x.id==cur),cl=claimOf(cur),me=myName(false);
  h+=`<div class="card"><h2 style="margin-top:0">${esc(t.name)} <span class="muted">(${esc(t.art)}${t.mobil?', mobil':''})</span></h2>`;
  if(t.mobil)h+=`<div class="hint">Standort im Fahrzeug: ${t.standort?'<b>'+esc(t.standort)+'</b>':'<i>noch nicht festgelegt – bitte in der Konfiguration eintragen</i>'}</div>`;
  if(!closed){
    h+='<div class="bar noprint">';
    if(!cl)h+=`<button onclick="claim('in_arbeit')">Bereich übernehmen</button><span class="muted">Damit sehen andere, dass du hier arbeitest.</span>`;
    else h+=`<span>${cl.state==='fertig'?'✔ Abgezeichnet von':'In Arbeit:'} <b>${esc(cl.bearbeiter)}</b></span>`+(cl.state==='fertig'?'':`<button class="good" onclick="claim('fertig')">Bereich abzeichnen</button>`)+`<button onclick="claim('frei')">${cl.state==='fertig'?'Wieder öffnen':'Freigeben'}</button>`;
    h+='</div>';
  }
  {const bm=ML.filter(l=>l.top_id==cur),bo=bm.filter(l=>l.refill_status==='offen').length;
   if(bm.length&&!closed)h+=`<div class="bar noprint"><span><b>${bm.length}</b> Mängel in diesem Bereich${bo?', <b>'+bo+'</b> noch nicht behoben':' – alle bearbeitet'}</span><a href="/check/${ID}/nachfuellen?bereich=${cur}"><button class="${bo?'pri':''}">Jetzt nachfüllen</button></a></div>`;}
  let last=null;
  for(const it of topItems(cur)){const p=it.pfad.join(' › ');if(p!==last){h+=p?`<h3>${esc(p)}</h3>`:'';last=p;}h+=row(it);}
  h+='</div>';
  h+=`<div class="card noprint"><h2 style="margin-top:0">Fehler am Fahrzeug melden</h2><div class="hint">Für Schäden oder Mängel, die zu keiner Position der Liste gehören (z. B. Delle, Trage klemmt).</div><textarea id="fz" rows="2" oninput="FZD=this.value" placeholder="Was ist defekt oder beschädigt?">${esc(FZD)}</textarea><div class="bar"><button onclick="addFehler()">Fehler melden</button></div>`
    +(FL.length?'<ul>'+FL.map(f=>`<li>${esc(f.text)} <span class="hint">· ${esc(f.gemeldet_von)}, ${esc(f.erstellt.slice(0,16).replace('T',' '))} · ${esc(f.status)}</span></li>`).join('')+'</ul>':'')+'</div>';
  if(ME.rolle==='admin')h+=`<div class="bar noprint"><button style="background:#b3261e;color:#fff" onclick="delThis()">Check löschen …</button><span class="muted">Nur Administrator. Löscht den Check endgültig.</span></div>`;
  if(!closed)h+=`<div class="bar"><button class="pri" onclick="finish()">Check abschließen → Nachfüllliste</button><span class="muted">${S.tops.filter(x=>{const k=claimOf(x.id);return k&&k.state==='fertig';}).length} von ${S.tops.length} Bereichen abgezeichnet</span></div>`;
  $('#app').innerHTML=h;
}
function toggle(id){open[id]=!open[id];render();}
function grSel(it,r){const d=draft[it.id];if(d&&d.gr)return d.gr;return r&&r.groesse?r.groesse.split(',').map(x=>x.trim()):[];}
function pickGr(id,g){const it=S.items.find(i=>i.id===id),cur=grSel(it,S.results[id]).slice(),k=cur.indexOf(g);k>=0?cur.splice(k,1):cur.push(g);draft[id]=Object.assign(draft[id]||{},{gr:cur});render();}
function pick(id,k){draft[id]=Object.assign(draft[id]||{},{status:k});render();}
async function save(id,p){
  const n=myName();if(!n)return;p.item_id=id;p.bearbeiter=n;
  try{const r=await api('/api/check/'+ID+'/result',p);S.results[id]=r.result;open[id]=false;delete draft[id];await loadM();
    if(p.status==='ok'&&r.result.status==='abgelaufen')toast('Verfallsdatum zu nah: als „abgelaufen“ erfasst');render();}catch(e){alert(e.message);}
}
function quickOk(id){const dv=$('#vd'+id);if(dv&&!dv.value){dv.focus();toast('Bitte zuerst das Verfallsdatum eintragen.');return;}save(id,{status:'ok',verfall_datum:(($('#vd'+id)||{}).value||''),messwert:(($('#mw'+id)||{}).value||'')});}
function saveMangel(id){
  const r=S.results[id]||{},cs=(draft[id]&&draft[id].status)||(r.status&&r.status!=='ok'&&r.status!=='na'?r.status:'fehlt');
  const it=S.items.find(i=>i.id===id);
  if(it.groessen&&!grSel(it,r).length)return alert('Bitte die betroffene Größe wählen.');
  save(id,{status:cs,groesse:grSel(it,r),ist:(($('#is'+id)||{}).value||''),verfall_datum:(($('#pv'+id)||{}).value||''),bemerkung:(($('#bm'+id)||{}).value||'')});
}
async function claim(state){
  const n=myName();if(!n)return;
  if(state==='fertig'){const open_=topItems(cur).filter(i=>!S.results[i.id]).length;if(open_&&!confirm(open_+' Positionen ohne Eintrag. Trotzdem abzeichnen?'))return;}
  await api('/api/check/'+ID+'/claim',{container_id:cur,bearbeiter:n,state});poll();
  const st=await api('/api/check/'+ID+'/state');S.claims=st.claims;await loadM();render();
}
async function finish(){
  const total=S.items.length,done=S.items.filter(i=>S.results[i.id]).length;
  if(done<total&&!confirm((total-done)+' Positionen sind noch ohne Eintrag. Check trotzdem abschließen?'))return;
  const n=myName();if(!n)return;
  await api('/api/check/'+ID+'/finish',{bearbeiter:n});location.href='/check/'+ID+'/nachfuellen';
}
let FL=[],FZD='';
async function loadFehler(){try{FL=(await api('/api/check/'+ID+'/fehler')).fehler;}catch(e){}}
async function addFehler(){const t=($('#fz').value||'').trim();if(!t)return alert('Bitte den Fehler beschreiben.');
  try{await api('/api/check/'+ID+'/fehler',{text:t});FZD='';await loadFehler();toast('Fehler gemeldet');render();}catch(e){alert(e.message);}}
async function reopen(){await api('/api/check/'+ID+'/reopen',{});load();}
async function delThis(){const kz=S.check.kennzeichen;
  const t=prompt('Check endgültig löschen?\\nAlle Ergebnisse, Auffüllungen und dazu gemeldete Fehler (inkl. QM-Haken) gehen verloren. Das lässt sich nicht rückgängig machen.\\n\\nZur Bestätigung das Kennzeichen eingeben: '+kz);
  if(t===null)return;if(t.trim().toUpperCase()!==kz.toUpperCase())return alert('Kennzeichen stimmt nicht – nichts gelöscht.');
  try{await api('/api/check/'+ID,undefined,'DELETE');location.href='/';}catch(e){alert(e.message);}
}
load();setInterval(poll,3000);
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

NACHFUELLEN_PAGE = HEAD + """
<div id="app" class="muted">Lade …</div>
<script>const ID={{cid}};</script>
{% raw %}<script>
""" + COMMON_JS + """
let D=null,F=(new URLSearchParams(location.search).get('bereich')||null);if(F)F=+F;
function setF(v){F=v;render();}
const MS={fehlt:'Fehlt',zu_wenig:'Zu wenig',abgelaufen:'Abgelaufen',defekt:'Defekt'};
async function load(){D=await api('/api/check/'+ID+'/mangel');render();showWho();}
function render(){
  const c=D.check;let h=`<h1>Nachfüllen: ${esc(c.rufname)} · ${esc(c.kennzeichen)}</h1><div class="muted">${esc(D.art_name)} · ${esc(c.datum)} · Check ${c.status==='offen'?'<b>noch offen</b>':'abgeschlossen'} · <a href="/check/${ID}">zurück zum Check</a> · <a href="/check/${ID}/protokoll.pdf" target="_blank">Prüfprotokoll (PDF)</a></div>`;
  const tc=D.tops.map(t=>[t,D.lines.filter(l=>l.top_id===t.id).length]).filter(x=>x[1]);
  if(tc.length>1||F)h+='<div class="tabs noprint"><div class="tab '+(F?'':'act')+'" onclick="setF(null)">Alle Bereiche<small>'+D.lines.length+'</small></div>'+tc.map(([t,n])=>'<div class="tab '+(F===t.id?'act':'')+'" onclick="setF('+t.id+')">'+esc(t.name)+'<small>'+n+'</small></div>').join('')+'</div>';
  const VL=F?D.lines.filter(l=>l.top_id===F):D.lines;
  for(const LI of D.listen){
    const liste=LI.name,ls=VL.filter(l=>l.liste===liste);
    h+=`<div class="card"><h2 style="margin-top:0">${esc(liste)}${LI.entnahme?` <span class="muted">· Entnahme aus: ${esc(LI.entnahme)}</span>`:''}</h2>`;
    if(!ls.length)h+='<div class="muted">Nichts nachzufüllen.</div>';
    for(const l of ls){
      const done=l.refill_status!=='offen';
      h+=`<div class="row ${done?(l.rest>0?'bad':'ok'):''}"><div class="soll">${l.need}×</div><div><div class="name">${esc(l.name)} <span class="badge b-bad">${MS[l.mangel]}${l.mangel==='zu_wenig'&&l.ist!=null?' (vorhanden '+l.ist+')':''}</span></div><div class="hint">${esc(l.ort)}${l.verfall_datum?' · Verfall '+esc(l.verfall_datum):''}${l.bemerkung?' · „'+esc(l.bemerkung)+'“':''}${l.kategorie==='Hygiene'?' · Hygiene':''}</div>${done?`<div class="hint"><b>${l.refill_status==='aufgefuellt'?'Aufgefüllt: '+l.menge:'Nicht verfügbar'}</b>${l.rest>0?' · '+l.rest+' fehlen → Bestellung':''}</div>`:''}</div>
        <div class="acts"><input type="number" min="0" id="m${l.item_id}" value="${done&&l.refill_status==='aufgefuellt'?l.menge:l.need}" style="width:80px" title="Menge aufgefüllt"><button class="good" onclick="act(${l.item_id},'aufgefuellt')">Aufgefüllt</button><button class="bad" onclick="act(${l.item_id},'nicht_verfuegbar')">Nicht verfügbar</button>${done?`<button class="small" onclick="act(${l.item_id},'offen')">zurücksetzen</button>`:''}</div></div>`;
    }
    h+='</div>';
  }
  const miss=D.lines.filter(l=>l.rest>0);
  h+='<h2>Bestellung / Fehlmeldung</h2>';
  for(const LI of D.listen){
    const liste=LI.name,tit=esc(LI.titel||LI.name),ls=miss.filter(l=>l.liste===liste);
    h+=`<div class="card"><h3 style="margin-top:0">${tit} – für Fahrzeug ${esc(c.kennzeichen)}</h3>`;
    if(c.status==='offen'&&ls.length)h+='<div class="hint">Check noch nicht abgeschlossen – die Mengen können sich noch ändern.</div>';
    h+=ls.length?'<table><tr><th>Material</th><th>Menge</th></tr>'+ls.map(l=>`<tr><td>${esc(l.name)}</td><td>${l.rest}</td></tr>`).join('')+'</table><p class="noprint"><a href="/check/'+ID+'/resteliste?liste='+LI.id+'" target="_blank"><button>Druckansicht</button></a> <a href="/check/'+ID+'/resteliste.pdf?liste='+LI.id+'" target="_blank"><button>PDF</button></a> <button onclick="copy('+LI.id+')">Als Text kopieren</button>'+(D.mail_ok&&LI.mail_an?' <button onclick="mailIt('+LI.id+')">Per E-Mail senden</button>':'')+'</p>'+ordBar(LI,ls):'<div class="muted">Nichts zu bestellen (oder noch nicht bearbeitet).</div>';
    h+='</div>';
  }
  $('#app').innerHTML=h;
}
function ordBar(LI,ls){
  const all=ls.every(l=>l.bestellt),any=ls.some(l=>l.bestellt),o=ls.find(l=>l.bestellt_von);
  if(all)return '<div class="bar noprint"><span class="badge b-ok">weitergegeben / bestellt</span><span class="muted">'+(o?'von '+esc(o.bestellt_von)+' am '+esc((o.bestellt_am||'').slice(0,16).replace('T',' ')):'')+'</span><button class="small" onclick="ord('+LI.id+',true)">Zurücknehmen</button></div>';
  return '<div class="bar noprint">'+(any?'<span class="muted">Teilweise weitergegeben – neue Positionen sind noch offen.</span>':'')+'<button class="good" onclick="ord('+LI.id+',false)">Resteliste weitergegeben / bestellt</button></div>';
}
async function mailIt(id){
  const LI=D.listen.find(x=>x.id===id),n=myName();if(!n)return;
  const op=D.lines.filter(l=>l.liste===LI.name&&l.refill_status==='offen').length;
  if(!confirm('Resteliste als PDF an '+LI.mail_an+' senden?'+(op?'\\n\\nAchtung: '+op+' Positionen sind noch nicht bearbeitet und stehen nicht in der Liste.':'')+'\\n\\nDanach gilt sie als weitergegeben.'))return;
  try{await api('/api/check/'+ID+'/resteliste/mail',{liste:id});toast('E-Mail gesendet');load();}catch(e){alert(e.message);}
}
async function ord(id,undo){
  const LI=D.listen.find(x=>x.id===id),n=myName();if(!n)return;
  const op=D.lines.filter(l=>l.liste===LI.name&&l.refill_status==='offen').length;
  if(!undo&&op&&!confirm(op+' Positionen dieser Liste sind noch nicht bearbeitet und stehen nicht in der Resteliste. Trotzdem als weitergegeben markieren?'))return;
  await api('/api/check/'+ID+'/bestellt',{liste:LI.name,undo,bearbeiter:n});load();
}
async function act(item,status){
  const n=myName();if(!n)return;const m=status==='aufgefuellt'?(+($('#m'+item).value)||0):0;
  await api('/api/check/'+ID+'/refill',{item_id:item,status,menge:m,bearbeiter:n});load();
}
function copy(id){const LI=D.listen.find(x=>x.id===id),liste=LI.name;const c=D.check;const t=D.lines.filter(l=>l.liste===liste&&l.rest>0).map(l=>l.rest+' × '+l.name).join('\\n');
  navigator.clipboard.writeText((LI.titel||liste)+' – '+c.kennzeichen+' – '+c.datum+'\\n'+t).then(()=>toast('Kopiert'));}
load();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

RESTE_PAGE = HEAD + """
<div class="noprint bar"><button class="pri" onclick="window.print()">Drucken</button><a href="javascript:history.back()"><button>Zurück</button></a></div>
<h1>{{ m.titel }}</h1>
<p><b>Fahrzeug:</b> {{ m.rufname }} · {{ m.kennzeichen }} &nbsp; <b>Wache:</b> {{ m.wache }}<br>
<b>Check:</b> {{ m.art_name }} vom {{ m.datum }}{% if m.offen %} (noch nicht abgeschlossen){% endif %}{% if m.entnahme %}<br><b>Entnahme aus:</b> {{ m.entnahme }}{% endif %}</p>
{% if rows %}<table><tr><th>Material</th><th style="width:70px;text-align:center">Menge</th><th>Bestellnr.</th></tr>
{% for r in rows %}<tr><td>{{ r.name }}</td><td style="text-align:center">{{ r.menge }}</td><td>{{ r.bestellnr }}</td></tr>{% endfor %}</table>
{% else %}<p>Nichts zu bestellen.</p>{% endif %}
<p style="margin-top:28px">{% if m.weitergegeben %}Weitergegeben/bestellt von {{ m.weitergegeben[0] }} am {{ m.weitergegeben[1] }}{% else %}Weitergegeben an: ______________________ &nbsp; am: ____________ &nbsp; Name: ______________________{% endif %}</p>
<p class="muted">Erstellt am {{ m.erstellt }} von {{ m.von }} · Fahrzeugcheck {{ ver.version }}</p>
</main></body></html>"""

ARCHIV_PAGE = HEAD + """
<h1>Archiv – alle Checks</h1>
<div id="app" class="muted">Lade …</div>
{% raw %}<script>
""" + COMMON_JS + """
let ST=null,R=[],TOTAL=0,F={q:'',von:'',bis:'',art:'',status:'',wache_id:'',typ:'',alt:''},MON=6;
async function init(){ST=await api('/api/stamm');await load(true);showWho();}
function qs(off){const p=new URLSearchParams();for(const k in F)if(F[k])p.set(k,F[k]);p.set('offset',off||0);return p.toString();}
async function load(reset){
  const r=await api('/api/archiv?'+qs(reset?0:R.length));MON=r.monate;TOTAL=r.total;R=reset?r.checks:R.concat(r.checks);draw(!reset);
}
function setF(k,v){F[k]=v;load(true);}
let tm=null;function typing(v){F.q=v;clearTimeout(tm);tm=setTimeout(()=>load(true),300);}
function filters(){
  return `<div class="card noprint"><div class="grid">
   <div><label>Suche (Rufname, Kennzeichen, Mitarbeiter)</label><input id="fq" value="${esc(F.q)}" oninput="typing(this.value)"></div>
   <div><label>Datum von</label><input type="date" value="${F.von}" onchange="setF('von',this.value)"></div>
   <div><label>Datum bis</label><input type="date" value="${F.bis}" onchange="setF('bis',this.value)"></div>
   <div><label>Check-Art</label><select onchange="setF('art',this.value)"><option value="">alle</option><option value="monat" ${F.art==='monat'?'selected':''}>Monatscheck</option><option value="quartal" ${F.art==='quartal'?'selected':''}>Quartalscheck</option></select></div>
   <div><label>Status</label><select onchange="setF('status',this.value)"><option value="">alle</option><option value="offen" ${F.status==='offen'?'selected':''}>offen</option><option value="abgeschlossen" ${F.status==='abgeschlossen'?'selected':''}>abgeschlossen</option></select></div>
   <div><label>Wache</label><select onchange="setF('wache_id',this.value)"><option value="">alle</option>${ST.wachen.map(w=>`<option value="${w.id}" ${String(F.wache_id)===String(w.id)?'selected':''}>${esc(w.name)}</option>`).join('')}</select></div>
   <div><label>Fahrzeugtyp</label><select onchange="setF('typ',this.value)"><option value="">alle</option>${Object.keys(ST.typen).map(k=>`<option value="${esc(k)}" ${F.typ===k?'selected':''}>${esc(ST.typen_kurz[k]||ST.typen[k])}</option>`).join('')}</select></div>
   <div><label>Aufbewahrung</label><select onchange="setF('alt',this.value)"><option value="">alle</option><option value="1" ${F.alt==='1'?'selected':''}>älter als ${MON} Monate</option></select></div>
  </div></div>`;
}
function draw(keepFocus){
  const act=document.activeElement&&document.activeElement.id==='fq';const pos=act?document.activeElement.selectionStart:0;
  let h=filters();
  h+='<div class="card">'+(R.length?'<table><tr><th>Datum</th><th>Art</th><th>Fahrzeug</th><th>Wache</th><th>Mitarbeiter</th><th>Typ</th><th>Status</th><th class="noprint"></th></tr>'
   +R.map(c=>`<tr><td>${esc(c.datum)}${c.alt?` <span class="badge b-warn" title="Älter als ${MON} Monate (Aufbewahrungsfrist erreicht)">⏳ &gt; ${MON} Mon.</span>`:''}</td><td>${c.art==='quartal'?'<span class="badge b-warn">Quartal</span>':'Monat'}</td><td>${esc(c.rufname)} · ${esc(c.kennzeichen)}</td><td>${esc(c.wache)}</td><td>${esc((c.mitarbeiter||[]).join(', '))}${c.abgeschlossen_von?`<div class="hint">abgeschlossen: ${esc(c.abgeschlossen_von)}</div>`:''}</td><td>${esc(ST.typen_kurz[c.typ]||c.typ)}</td><td><span class="badge ${c.status==='offen'?'b-warn':'b-ok'}">${c.status}</span></td><td class="noprint"><a href="/check/${c.id}">${c.status==='offen'?'weiter':'ansehen'}</a> · <a href="/check/${c.id}/nachfuellen">Nachfüllen</a> · <a href="/check/${c.id}/protokoll.pdf" target="_blank">PDF</a>${ME.rolle==='admin'?` · <a href="#" style="color:#b3261e" onclick="delCheck(${c.id},'${esc(c.kennzeichen)}');return false">löschen</a>`:''}</td></tr>`).join('')+'</table>'
   :'Keine Checks gefunden.')
   +`<div class="bar noprint"><span class="muted">${R.length} von ${TOTAL} Checks</span>${R.length<TOTAL?'<button onclick="load(false)">Mehr anzeigen</button>':''}<button onclick="window.print()">Drucken</button></div></div>`;
  $('#app').innerHTML=h;
  if(act){const e=$('#fq');e.focus();try{e.setSelectionRange(pos,pos);}catch(x){}}
}
async function delCheck(id,kz){
  const t=prompt('Check endgültig löschen?\\nAlle Ergebnisse, Auffüllungen und dazu gemeldete Fehler (inkl. QM-Haken) gehen verloren. Das lässt sich nicht rückgängig machen.\\n\\nZur Bestätigung das Kennzeichen eingeben: '+kz);
  if(t===null)return;if(t.trim().toUpperCase()!==kz.toUpperCase())return alert('Kennzeichen stimmt nicht – nichts gelöscht.');
  try{await api('/api/check/'+id,undefined,'DELETE');toast('Check gelöscht');load(true);}catch(e){alert(e.message);}
}
init();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

FEHLER_PAGE = HEAD + """
<h1>Fehlerübersicht</h1>
<p class="muted">Defekte und Mängel aus den Checks sowie gemeldete Fehler am Fahrzeug – zum Ansprechen oder für eine Meldung im QM-System.</p>
<div id="app" class="muted">Lade …</div>
{% raw %}<script>
""" + COMMON_JS + """
let L=[],fArt={defekt:1,fahrzeug:1,fehlt:0,zu_wenig:0,abgelaufen:0},fSt={offen:1,angesprochen:1,erledigt:0},fQm=0;
const AN={defekt:'Defekt',fahrzeug:'Fahrzeug',fehlt:'Fehlt',zu_wenig:'Zu wenig',abgelaufen:'Abgelaufen'},SN={offen:'Offen',angesprochen:'Angesprochen',erledigt:'Erledigt'};
async function load(){L=(await api('/api/fehler')).fehler;render();showWho();}
const vis=()=>L.filter(l=>(fArt[l.art]||l.geraet)&&fSt[l.status]&&(!fQm||!l.qm));
function render(){
  const v=vis();
  let h='<div class="card noprint"><b>Art:</b> '+Object.keys(AN).map(k=>`<button class="${fArt[k]?'sel':''}" onclick="fArt.${k}=${fArt[k]?0:1};render()">${AN[k]} (${L.filter(l=>l.art===k).length})</button>`).join(' ')
   +'<br><b>Status:</b> '+Object.keys(SN).map(k=>`<button class="${fSt[k]?'sel':''}" onclick="fSt.${k}=${fSt[k]?0:1};render()">${SN[k]} (${L.filter(l=>l.status===k).length})</button>`).join(' ')
   +` <button class="${fQm?'sel':''}" onclick="fQm=${fQm?0:1};render()">Nur ohne QM-Ticket (${L.filter(l=>!l.qm).length})</button>`+' <button onclick="window.print()">Drucken</button> <button onclick="csv()">Als CSV</button></div>';
  h+='<div class="card">'+(v.length?'<table><tr><th>Fahrzeug</th><th>Fehler</th><th>Gemeldet</th><th>Status</th><th>QM-Ticket</th></tr>'+v.map(l=>`<tr><td><b>${esc(l.rufname)}</b><div class="hint">${esc(l.kennzeichen)}${l.wache?' · '+esc(l.wache):''}</div></td>`
   +`<td><span class="badge ${l.art==='defekt'||l.art==='fahrzeug'?'b-bad':''}">${AN[l.art]}</span> <b>${esc(l.titel)}</b><div class="hint">${esc(l.ort)}${l.ort&&l.text?' · ':''}${esc(l.text)}</div></td>`
   +`<td class="hint">${esc(l.datum)}<br>${esc(l.von)}</td>`
   +`<td><select class="noprint" onchange="setSt('${l.key}',this.value)">${Object.keys(SN).map(k=>`<option value="${k}" ${l.status===k?'selected':''}>${SN[k]}</option>`).join('')}</select><span class="print-only">${SN[l.status]}</span>${l.status_von?`<div class="hint">${esc(l.status_von)}, ${esc(l.status_am)}</div>`:''}</td>`
   +`<td><label style="display:flex;gap:8px;align-items:center"><input type="checkbox" style="width:26px;min-height:26px" ${l.qm?'checked':''} onchange="setQm('${l.key}',this.checked)">geschrieben</label>${l.qm_von?`<div class="hint">${esc(l.qm_von)}, ${esc(l.qm_am)}</div>`:''}</td></tr>`).join('')+'</table>':'<div class="muted">Keine Einträge.</div>')+'</div>';
  $('#app').innerHTML=h;
}
async function setSt(k,s){try{await api('/api/fehler/status',{key:k,status:s});await load();}catch(e){alert(e.message);}}
async function setQm(k,v){try{await api('/api/fehler/qm',{key:k,qm:v});await load();}catch(e){alert(e.message);}}
function csv(){const q=s=>'"'+String(s==null?'':s).replace(/"/g,'""')+'"';
  const r=[['Rufname','Kennzeichen','Wache','Art','Fehler','Ort','Hinweis','Datum','Gemeldet von','Status','QM-Ticket']].concat(vis().map(l=>[l.rufname,l.kennzeichen,l.wache,AN[l.art],l.titel,l.ort,l.text,l.datum,l.von,SN[l.status],l.qm?'ja':'nein']));
  const b=new Blob(['\\ufeff'+r.map(x=>x.map(q).join(';')).join('\\n')],{type:'text/csv'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='fehler.csv';a.click();}
load();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

BESTELLUNG_PAGE = HEAD + """
<h1>Offene Bestellungen</h1>
<p class="muted">Alle Mengen aus abgeschlossenen Checks, die weder aufgefüllt noch als bestellt markiert sind – pro Artikel zusammengefasst.</p>
<div id="app" class="muted">Lade …</div>
{% raw %}<script>
""" + COMMON_JS + """
let L=[],LS=[];
async function load(){const r=await api('/api/bestellung');L=r.lines;LS=r.listen;render();showWho();}
function render(){
  let h='';
  for(const LI of LS){
    const liste=LI.name,tit=esc(LI.titel||LI.name),ls=L.filter(l=>l.liste===liste);
    h+=`<div class="card"><h2 style="margin-top:0">${tit}</h2>`;
    h+=ls.length?'<table><tr><th>Artikel</th><th>Menge</th><th>Bestellnr.</th><th>Fahrzeuge</th></tr>'+ls.map(l=>`<tr><td>${esc(l.name)}</td><td><b>${l.menge}</b></td><td>${esc(l.bestellnr||'')}</td><td class="hint">${esc(l.fahrzeuge.join(', '))}</td></tr>`).join('')+`</table><p class="noprint"><button onclick="window.print()">Drucken</button> <button onclick="copy(${LI.id})">Als Text kopieren</button> <button class="pri" onclick="ordered(${LI.id})">Alle als bestellt markieren</button></p>`:'<div class="muted">Nichts offen.</div>';
    h+='</div>';
  }
  $('#app').innerHTML=h;
}
function copy(id){const liste=LS.find(x=>x.id===id).name;navigator.clipboard.writeText(L.filter(l=>l.liste===liste).map(l=>l.menge+' × '+l.name).join('\\n')).then(()=>toast('Kopiert'));}
async function ordered(id){const liste=LS.find(x=>x.id===id).name;if(!confirm('Alle offenen Positionen dieser Liste als bestellt markieren?'))return;
  await api('/api/bestellung/bestellt',{keys:L.filter(l=>l.liste===liste).flatMap(l=>l.keys)});load();}
load();
</script>{% endraw %}</main><footer class="ver">Fahrzeugcheck · <a href="/version">Version {{ ver.version }}</a> · Build {{ ver.build }} · <a href="/version">Changelog</a></footer></body></html>"""

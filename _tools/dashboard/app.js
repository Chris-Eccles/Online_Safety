const PAGES=[['overview','Overview'],['pupils','Pupils'],['pupil','Pupil report'],['topics','Topics'],['questions','Questions'],['objectives','Objectives'],['attitude','Attitude'],['effort','Hand-ins'],['boards','Boards'],['actions','Needs you'],['report','SLT report'],['settings','Settings']];
const $=id=>document.getElementById(id);let msg='';
function render(top){
 build();
 $('nav').innerHTML=`<span class="brand">Class Intelligence</span>`+PAGES.map(([k,l])=>`<a data-page="${k}" class="${ui.page===k?'on':''}">${l}</a>`).join('');
 $('tools').innerHTML=`<select id="group"><option value="All">All classes</option>${M.groups.map(g=>`<option ${g===ui.group?'selected':''}>${esc(g)}</option>`).join('')}</select>${[['All','All time'],['Last4','Last 4'],['Latest','Latest']].map(([k,l])=>`<button data-range="${k}" class="${ui.range===k?'on':''}">${l}</button>`).join('')}<button class="blue" data-do="add">Add this week's files</button>${canLink?(folder?`<button data-do="scan" title="${esc(folder.name)}">Read folder</button><button data-do="unlink">Unlink</button>`:'<button data-do="link">Link folder</button>'):''}<button data-do="save">Save class file</button><button data-do="hide">${ui.hide?'Show names':'Hide names'}</button><button data-do="demo">${demo?'Close demo':'Demo'}</button><span style="color:#fbbf24">${demo?'DEMO: made-up pupils':''}</span><span class="sub">${esc(msg)}</span>`;
 $('main').innerHTML=!M.all.length&&ui.page!=='settings'?head('Nothing loaded yet',"Press Add this week's files, or Demo to look around."):V[ui.page]();
 if(top)scrollTo(0,0)}
const go=page=>{ui.page=page;render(true)};
function download(name,text){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text]));a.download=name;a.click()}
const ACTIONS={link:linkFolder,scan:()=>scanFolder(true),unlink:unlinkFolder,add:()=>$('files').click(),print:()=>{document.querySelectorAll('details').forEach(d=>d.open=false);print()},hide:()=>{ui.hide=!ui.hide;render()},
 demo:()=>{demo=demo?null:makeDemo();ui.group='All';ui.pupil=ui.topic=ui.q=ui.board=null;msg='';render(true)},
 save:()=>download('class-file-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify({format:'abity-class-file-v1',hand:Object.values(store.hand),boards:Object.values(store.boards),...Object.fromEntries(MAPS.map(k=>[k,store[k]])),bounds:store.bounds})),
 csv:()=>{const cell=v=>{let s=String(v??'');if(/^[=+\-@]/.test(s))s="'"+s;return'"'+s.replace(/"/g,'""')+'"'};download('pupil-summary.csv','\ufeff'+[['Pupil','Class','Recent %','Change','Estimate','Target','Teacher grade','Attitude','Handed in','Set'],...M.pupils.map(p=>[p.label,p.group,Math.round(p.now),Math.round(p.change),p.grade,p.target,p.judge,p.atl,p.hs.length,p.set])].map(r=>r.map(cell).join(',')).join('\r\n'))},
 wipe:()=>{if(demo){msg='Close the demo first.';return render()}if(confirm('Delete every hand-in, board, grade and name merge from this browser? Save a class file first if you want a copy.')){store={hand:{},boards:{},alias:{},targets:{},judge:{},atl:{},bounds:store.bounds};persist();unlinkFolder();msg='Cleared.';render(true)}}};
document.addEventListener('click',e=>{const el=e.target.closest('[data-pupil],[data-topic],[data-q],[data-page],[data-do],[data-range],[data-qsort],[data-board]');if(!el)return;const d=el.dataset;
 if(d.do)return ACTIONS[d.do]();if(d.range){ui.range=d.range;return render()}if(d.qsort){ui.qsort=d.qsort;return render()}if(d.board){ui.board=+d.board;return render()}
 if(d.pupil){ui.pupil=d.pupil;return go('pupil')}if(d.topic){ui.topic=d.topic;return go('topics')}if(d.q){ui.q=d.q;return go('questions')}if(d.page)go(d.page)});
document.addEventListener('change',async e=>{const t=e.target;
 if(t.id==='group'){ui.group=t.value;ui.board=null;render()}
 else if(t.id==='pick'){ui.pupil=t.value;render(true)}
 else if(t.dataset.set){const m=demo||store;if(t.value)m[t.dataset.set][ui.pupil]=t.value;else delete m[t.dataset.set][ui.pupil];persist();render()}
 else if(t.id==='alias'&&t.value){const p=M.by.get(ui.pupil);if(!confirm(`Treat "${p.name}" as "${t.value}" from now on?`))return;
   const to=t.value;M.all.filter(h=>h.group===p.group&&h.name===p.name).forEach(h=>store.alias[h.raw+'|'+p.group]=to);for(const k in store.alias)if(k.endsWith('|'+p.group)&&store.alias[k]===p.name)store.alias[k]=to;persist();ui.pupil=to+'|'+p.group;render()}
 else if(t.dataset.bound){const[k,g]=t.dataset.bound.split('|');store.bounds=store.bounds||JSON.parse(JSON.stringify(DEFAULT_BOUNDS));store.bounds[k][g]=Math.max(0,Math.min(100,num(t.value)));persist();render()}
 else if(t.id==='files'){const n={ok:0,dup:0,bad:0};for(const f of t.files){try{ingestAny(JSON.parse(await f.text()),n)}catch(_){n.bad++}}t.value='';demo=null;persist();msg=`Added ${n.ok}`+(n.dup?`, ${n.dup} already held`:'')+(n.bad?`, ${n.bad} not recognised`:'');render()}});
document.addEventListener('input',e=>{if(e.target.id==='find'){ui.find=e.target.value;const at=e.target.selectionStart;render();const f=$('find');f.focus();f.setSelectionRange(at,at)}});
load().then(async()=>{folder=canLink?await kv('readonly',s=>s.get('folder')):null;if(!folder&&!Object.keys(store.hand).length)demo=makeDemo();render();await scanFolder(false)});

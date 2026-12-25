/* ---------- storage: IndexedDB so a year of hand-ins fits ---------- */
let store={hand:{},boards:{},alias:{},targets:{},judge:{},atl:{},bounds:null},demo=null,db=null;
const MAPS=['alias','targets','judge','atl'];
function openDB(){return new Promise(res=>{try{const r=indexedDB.open('classintel',1);r.onupgradeneeded=()=>r.result.createObjectStore('s');r.onsuccess=()=>res(r.result);r.onerror=()=>res(null)}catch(e){res(null)}})}
async function load(){db=await openDB();
 const got=db&&await new Promise(res=>{const q=db.transaction('s').objectStore('s').get('all');q.onsuccess=()=>res(q.result);q.onerror=()=>res(null)});
 if(got)Object.assign(store,got);
 else try{const old=JSON.parse(localStorage.getItem('class3d-v1'));if(old){Object.assign(store.hand,old.hand);Object.assign(store.boards,old.boards)}}catch(e){}}
function persist(){if(demo)return;if(!db){alert('This browser cannot keep the data. Press Save class file before closing.');return}
 const t=db.transaction('s','readwrite');t.objectStore('s').put(store,'all');t.onerror=()=>alert('Saving failed. Press Save class file now.')}
function ingest(j){
 if(j?.kind==='board'&&Array.isArray(j.students)){const k='board|'+j.deck+'|'+j.class+'|'+j.opened_at;if(store.boards[k])return'dup';store.boards[k]=j;return'ok'}
 if(j?.homework&&j.student&&Array.isArray(j.questions)){const k=j.homework.code+'|'+j.student.name+'|'+j.student.group+'|'+(j.handed_in_at||j.submitted_at);if(store.hand[k])return'dup';store.hand[k]=j;return'ok'}
 return'bad'}
function ingestAny(j,n){if(j?.format==='abity-class-file-v1'){(j.hand||[]).forEach(x=>n[ingest(x)]++);(j.boards||[]).forEach(x=>n[ingest(x)]++);for(const k of MAPS)Object.assign(store[k],j[k]);if(j.bounds)store.bounds=j.bounds}else n[ingest(j)]++}

/* ---------- model ---------- */
const num=v=>Number.isFinite(+v)?+v:0, arr=v=>Array.isArray(v)?v:[], str=v=>v==null?'':String(v);
const esc=s=>str(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const sum=a=>a.reduce((t,v)=>t+v,0), avg=a=>a.length?sum(a)/a.length:null, pc=(g,o)=>o?100*g/o:null;
const median=a=>{if(!a.length)return null;const s=[...a].sort((x,y)=>x-y),m=s.length>>1;return s.length%2?s[m]:(s[m-1]+s[m])/2};
const colour=v=>v==null?'#475569':v>=70?'#22d3a0':v>=40?'#fbbf24':'#ff4d6d';
const isA=g=>/^1[23]/.test(g);
const DEFAULT_BOUNDS={gcse:{9:85,8:77,7:68,6:59,5:50,4:40,3:30,2:20,1:10},alevel:{'A*':80,A:70,B:60,C:50,D:40,E:30}};
const bounds=g=>(store.bounds||DEFAULT_BOUNDS)[isA(g)?'alevel':'gcse'];
const ladder=g=>Object.entries(bounds(g)).sort((a,b)=>b[1]-a[1]);
const gradeOf=(v,g)=>v==null?'–':(ladder(g).find(([,m])=>v>=m)||['U'])[0];
const nextUp=(v,g)=>[...ladder(g)].reverse().find(([,m])=>m>v);
const rank=(grade,g)=>ladder(g).map(x=>x[0]).reverse().indexOf(String(grade))+1;
/* Attitude to learning, 1 best to 4. Placeholder rules until the full descriptors arrive. */
const ATL={1:['Above and beyond','#22d3a0'],2:['Doing the work well enough','#38bdf8'],3:['Rushing, not really involved','#fbbf24'],4:['Not doing the work','#ff4d6d']};
function attitude(p,set,classMins){
 const done=p.hs.length/Math.max(1,set),qs=p.hs.flatMap(h=>h.qs),blank=qs.length?qs.filter(q=>!q.ans.trim()).length/qs.length:0;
 const stretch=qs.filter(q=>/stretch|challenge/i.test(q.section)),tried=stretch.length?stretch.filter(q=>q.ans.trim()).length/stretch.length:0;
 const speed=p.mins!=null&&classMins?p.mins/classMins:1,pct=x=>Math.round(100*x)+'%';
 if(done<.5)return[4,`handed in ${p.hs.length} of ${set}`];
 const why=[];if(done<.75)why.push(`handed in ${p.hs.length} of ${set}`);if(speed<.65)why.push('much quicker than the class');if(blank>.2)why.push(`${pct(blank)} of answers blank`);if(p.pastes>2)why.push(`${p.pastes} paste attempts`);
 if(why.length)return[3,why.join(', ')];
 if(done===1&&tried>=.9&&speed>=1.05&&!p.pastes)return[1,'everything in, stretch attempted, more time than most'];
 return[2,`handed in ${p.hs.length} of ${set}, ${pct(tried)} of stretch attempted`]}
let ui={page:'overview',group:'All',range:'All',hide:false,pupil:null,topic:null,q:null,board:null,qsort:'hard',find:''};
const rawName=h=>str(h.student.name).trim();
const canon=(n,g)=>(!demo&&store.alias[n+'|'+g])||n;
let M;
function build(){
 const src=demo||store;
 const all=Object.values(src.hand).map(h=>{const g=str(h.student.group),name=canon(rawName(h),g);
  return{name,raw:rawName(h),group:g,key:name+'|'+g,code:str(h.homework.code),title:str(h.homework.title),date:str(h.handed_in_at||h.submitted_at),
   pct:num(h.percent),score:num(h.score),total:num(h.homework.total_marks),mins:h.minutes_taken==null?null:num(h.minutes_taken),away:num(h.left_page_count),
   assist:!!h.accessibility_tools_used,pastes:num(h.pastes_total),mod:!!h.needs_moderation,check:!!h.needs_checking,
   sections:Object.entries(h.sections||{}).map(([k,v])=>({k,got:num(v.got),of:num(v.of)})),
   summary:h.summary||{},follow:h.follow_up||null,lesson:h.lesson||null,
   qs:arr(h.questions).map(q=>({id:str(q.id||q.number),n:str(q.number),section:str(q.section),text:str(q.question),max:num(q.max_marks),got:num(q.awarded),
     ans:str(q.student_answer),exp:str(q.expected),fb:str(q.feedback),pastes:num(q.pastes),secs:num(q.seconds_on_question)}))}
 }).sort((a,b)=>a.date.localeCompare(b.date));
 const latest=new Map();all.forEach(h=>latest.set(h.key+'|'+h.code,h));
 const groups=[...new Set(all.map(h=>h.group))].sort();if(ui.group!=='All'&&!groups.includes(ui.group))ui.group='All';
 let hs=[...latest.values()].sort((a,b)=>a.date.localeCompare(b.date)).filter(h=>ui.group==='All'||h.group===ui.group);
 const tmap=new Map();hs.forEach(h=>{if(!tmap.has(h.code))tmap.set(h.code,{code:h.code,title:h.title,date:h.date})});
 let topics=[...tmap.values()];if(ui.range!=='All')topics=topics.slice(ui.range==='Latest'?-1:-4);
 const keep=new Set(topics.map(t=>t.code));hs=hs.filter(h=>keep.has(h.code));
 topics.forEach(t=>{t.hs=hs.filter(h=>h.code===t.code);t.v=avg(t.hs.map(h=>h.pct));t.groups=new Set(t.hs.map(h=>h.group));t.mins=median(t.hs.map(h=>h.mins).filter(v=>v!=null))});
 const boards=Object.values(src.boards).filter(b=>ui.group==='All'||str(b.class)===ui.group).sort((a,b)=>str(b.opened_at).localeCompare(str(a.opened_at)));
 const pm=new Map();hs.forEach(h=>{if(!pm.has(h.key))pm.set(h.key,{key:h.key,name:h.name,group:h.group,hs:[]});pm.get(h.key).hs.push(h)});
 let i=0;const pupils=[...pm.values()].sort((a,b)=>a.key.localeCompare(b.key));
 const classMins=median(hs.map(h=>h.mins).filter(v=>v!=null));
 pupils.forEach(p=>{p.label=ui.hide?'Pupil '+(++i):p.name;
  const w=p.hs.map((_,j)=>Math.pow(1.35,j)),x=p.hs.map(h=>h.pct);
  p.v=avg(x);p.now=sum(x.map((v,j)=>v*w[j]))/sum(w);
  const prev=x.slice(-4,-1);p.change=prev.length?x[x.length-1]-avg(prev):0;
  p.spread=x.length>1?Math.sqrt(avg(x.map(v=>(v-p.v)**2))):15;
  p.grade=gradeOf(p.now,p.group);const half=Math.max(5,p.spread/Math.sqrt(Math.min(x.length,4)));p.lo=gradeOf(p.now-half,p.group);p.hi=gradeOf(Math.min(100,p.now+half),p.group);
  p.conf=x.length>=6&&p.spread<12?'fairly firm':x.length>=3?'tentative':'very early';
  p.judge=demo?str(demo.judge[p.key]):str(store.judge[p.key]);p.target=demo?str(demo.targets[p.key]||gradeOf(Math.min(100,p.v+6),p.group)):str(store.targets[p.key]);
  const set=topics.filter(t=>t.groups.has(p.group));p.set=set.length;
  p.missing=set.filter(t=>!p.hs.some(h=>h.code===t.code));
  p.pastes=sum(p.hs.map(h=>h.pastes));p.away=sum(p.hs.map(h=>h.away));p.mins=avg(p.hs.map(h=>h.mins).filter(v=>v!=null));
  p.boards=boards.filter(b=>str(b.class)===p.group).map(b=>({b,s:b.students.find(s=>canon(str(s.name).trim(),p.group)===p.name)})).filter(z=>z.s);
  p.sure=sum(p.boards.map(z=>num(z.s.sure_but_wrong)));
  [p.atlAuto,p.atlWhy]=attitude(p,p.set,classMins);const own=demo?demo.atl[p.key]:store.atl[p.key];p.atl=ATL[own]?+own:p.atlAuto;p.atlOwn=!!ATL[own];
 });
 const by=new Map(pupils.map(p=>[p.key,p]));
 const qm=new Map();hs.forEach(h=>h.qs.forEach(q=>{const k=h.code+'|'+q.id;if(!qm.has(k))qm.set(k,{k,code:h.code,title:h.title,n:q.n,text:q.text,section:q.section,exp:q.exp,max:q.max,a:[]});qm.get(k).a.push({...q,p:by.get(h.key)})}));
 const questions=[...qm.values()];questions.forEach(q=>{q.v=pc(sum(q.a.map(a=>a.got)),sum(q.a.map(a=>a.max)));q.blank=q.a.filter(a=>!a.ans.trim()).length;q.secs=avg(q.a.map(a=>a.secs).filter(Boolean));q.pastes=sum(q.a.map(a=>a.pastes))});
 const om=new Map();hs.forEach(h=>arr(h.lesson?.objectives).forEach(o=>{const t=str(o.objective).replace(/^Students can /,'');const k=h.code+'|'+t;if(!om.has(k))om.set(k,{k,code:h.code,title:h.title,text:t,by:new Map()});om.get(k).by.set(h.key,{s:str(o.status),m:num(o.marks),of:num(o.of)})}));
 M={all,hs,topics,pupils,by,groups,boards,questions,objectives:[...om.values()],classMins};
}
const tally=list=>{const m=new Map();list.filter(Boolean).forEach(x=>m.set(str(x),(m.get(str(x))||0)+1));return[...m].sort((a,b)=>b[1]-a[1])};
function swotPupil(p){const S=[],W=[],O=[],T=[];
 const diff=p.hs.map(h=>({h,d:h.pct-(M.topics.find(t=>t.code===h.code)?.v??h.pct)}));
 p.hs.filter(h=>h.pct>=70).slice(-4).forEach(h=>S.push(`${h.title}: ${Math.round(h.pct)}%`));
 diff.filter(x=>x.d>=10&&x.h.pct<70).forEach(x=>S.push(`${x.h.title}: ${Math.round(x.d)} points above the class`));
 tally(p.hs.flatMap(h=>arr(h.summary.strengths))).slice(0,3).forEach(([t,n])=>S.push(t+(n>1?` (${n} times)`:'')));
 p.hs.filter(h=>h.pct<50).slice(-4).forEach(h=>W.push(`${h.title}: ${Math.round(h.pct)}%`));
 tally(p.hs.flatMap(h=>arr(h.summary.weaknesses))).slice(0,3).forEach(([t,n])=>W.push(t+(n>1?` (${n} times)`:'')));
 tally(p.boards.flatMap(z=>arr(z.s.misconceptions).map(m=>m.misconception))).slice(0,3).forEach(([t])=>W.push('Board: '+t));
 const nx=nextUp(p.now,p.group);if(nx)O.push(`${Math.ceil(nx[1]-p.now)} points from grade ${nx[0]}`);
 p.hs.flatMap(h=>h.qs.filter(q=>q.got<q.max).map(q=>({t:h.title,q,l:q.max-q.got}))).sort((a,b)=>b.l-a.l).slice(0,2).forEach(x=>O.push(`Revisit ${x.t} Q${x.q.n}: ${x.l} marks dropped`));
 const closed=p.hs.filter(h=>h.follow?.gap_closed==='yes').length;if(closed)O.push(`Closed ${closed} gap${closed>1?'s':''} on follow-up tasks, so feedback is working`);
 if(p.change>=8)O.push(`Latest score is ${Math.round(p.change)} points above recent average`);
 if(p.change<=-8)T.push(`Slipping: ${Math.round(-p.change)} points below recent average`);
 if(p.missing.length)T.push(`Not handed in: ${p.missing.map(t=>t.title).join(', ')}`);
 if(p.sure)T.push(`Sure but wrong ${p.sure} time${p.sure>1?'s':''} on class boards`);
 if(p.pastes)T.push(`${p.pastes} paste attempt${p.pastes>1?'s':''}`);
 if(p.away>p.hs.length*3)T.push(`Left the page often (${p.away} times)`);
 if(p.target&&rank(p.grade,p.group)<rank(p.target,p.group))T.push(`Estimate ${p.grade} is below target ${p.target}`);
 return{S,W,O,T}}
function swotClass(){const S=[],W=[],O=[],T=[],t=[...M.topics].sort((a,b)=>b.v-a.v),P=M.pupils;
 t.slice(0,3).filter(x=>x.v>=55).forEach(x=>S.push(`${x.title}: class average ${Math.round(x.v)}%`));
 const up=P.filter(p=>p.change>=8).length;if(up)S.push(`${up} pupils improving`);
 S.push(`${P.filter(p=>!p.missing.length).length} of ${P.length} pupils have handed in everything`);
 [...t].reverse().slice(0,3).filter(x=>x.v<60).forEach(x=>W.push(`${x.title}: class average ${Math.round(x.v)}%`));
 [...M.questions].sort((a,b)=>a.v-b.v).slice(0,3).forEach(q=>W.push(`${q.title} Q${q.n}: ${Math.round(q.v)}% of marks gained`));
 const near=P.filter(p=>{const n=nextUp(p.now,p.group);return n&&n[1]-p.now<=4});if(near.length)O.push(`${near.length} pupils within 4 points of the next grade`);
 tally(M.hs.flatMap(h=>arr(h.summary.weaknesses))).slice(0,3).forEach(([x,n])=>O.push(`Reteach: ${x} (${n} hand-ins)`));
 const slip=P.filter(p=>p.change<=-8).length;if(slip)T.push(`${slip} pupils slipping`);
 const miss=P.filter(p=>p.missing.length>1).length;if(miss)T.push(`${miss} pupils have missed two or more`);
 const below=P.filter(p=>p.target&&rank(p.grade,p.group)<rank(p.target,p.group)).length;if(below)T.push(`${below} pupils currently below target`);
 const sure=sum(P.map(p=>p.sure));if(sure)T.push(`${sure} confident wrong answers on boards`);
 return{S,W,O,T}}

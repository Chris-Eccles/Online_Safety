/* abity.co.uk GCSE prep pages (/gcse/<lesson id>). The Env Sci pre-learning missions engine, ported to MGS navy.
   Content comes from DATA (built by _tools/build_gcse_prep.py). Progress stays in this browser. */
/* Generic pre-learning missions engine. Content comes from DATA. */
const D=DATA;
const KEY='abity-prep-'+D.slug;
const BADGE_ICONS=['🎬','💡','🔗','🧭','🗂️','⚡','✍️','🎓','🧩','🔬'];
/* ---- build mission list ---- */
const MIS=[];
MIS.push({kind:'watch',title:'Watch first'});
D.ideas.forEach(m=>MIS.push({kind:'idea',title:m.tab,m}));
const LABS=D.labs||[];if(LABS.length)MIS.push({kind:'lab',title:'Lab'});
MIS.push({kind:'sort',title:'Sort it'});
MIS.push({kind:'quiz',title:'Quick-fire quiz'});
MIS.push({kind:'exam',title:'Exam questions'});
MIS.push({kind:'ready',title:'Ready for class'});
/* ---- XP table ---- */
const MAXES={m1p:10,m1v:30,m1d:20};
D.ideas.forEach((m,i)=>{const n=i+2;m._keys=[];
  (m.checks||[]).forEach((c,j)=>{const k='i'+n+'c'+j;MAXES[k]=c.type==='order'?30:20;m._keys.push(k)});});
MAXES.sort=D.sort.cards.length*10;MAXES.quiz=D.quiz.length*15;MAXES.exam=D.exam.length*10;MAXES.flips=20;MAXES.think=30;
LABS.forEach((L,k)=>{(L.challenges||[]).forEach((c,j)=>MAXES['lab'+k+'c'+j]=25);(L.explain||[]).forEach((x,j)=>MAXES['lab'+k+'e'+j]=x.m*5)});
D.exam.forEach((x,i)=>MAXES['exm'+i]=x.m*5);
const MAXXP=Object.values(MAXES).reduce((a,b)=>a+b,0);
const RANKS=D.ranks.map((r,i)=>[Math.round(i*MAXXP*0.85/(D.ranks.length-1)),r]);
let S={awards:{},mission:1,think:''};
try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&s.awards)S=Object.assign(S,s)}catch(e){}
function save(){try{S.pct=Math.round(100*xp()/MAXXP)||0;localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function xp(){return Object.values(S.awards).reduce((a,b)=>a+b,0)}
function has(k){return (S.awards[k]||0)>0}
function award(k,amt){amt=Math.min(amt,MAXES[k]??amt);const prev=S.awards[k]||0;
  if(amt>prev){S.awards[k]=amt;save();toast('+'+(amt-prev)+' XP');updateXP();updateChips();milestone();}}
let toastT;
function toast(t){const el=document.getElementById('toast');document.getElementById('toastText').innerHTML='<b>'+t+'</b>';el.classList.add('show');clearTimeout(toastT);toastT=setTimeout(()=>el.classList.remove('show'),1500)}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function fb(id,ok,msg){const e=document.getElementById(id);e.className='feedback '+(ok?'ok':'bad');e.innerHTML=msg}
function num(v){return String(v).replace(/[,\s]/g,'').toLowerCase()}
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const DONE={};
MIS.forEach((m,i)=>{const n=i+1;
  if(m.kind==='watch')DONE[n]=()=>['m1p','m1v','m1d'].every(has);
  if(m.kind==='idea')DONE[n]=()=>m.m._keys.every(has);
  if(m.kind==='sort')DONE[n]=()=>has('sort');
  if(m.kind==='quiz')DONE[n]=()=>has('quiz')||S.quizDone;
  if(m.kind==='exam')DONE[n]=()=>(S.awards.exam||0)>=MAXES.exam;
  if(m.kind==='ready')DONE[n]=()=>has('think');
  if(m.kind==='lab')DONE[n]=()=>LABS.every((L,k)=>(L.challenges||[]).every((c,j)=>has('lab'+k+'c'+j)));
});
function updateXP(){const x=xp();document.getElementById('xptext').textContent=x+' / '+MAXXP+' XP';
  document.getElementById('xpbar').style.width=(100*x/MAXXP)+'%';
  let r=RANKS[0][1];for(const [t,n] of RANKS)if(x>=t)r=n;
  const rk=document.getElementById('rank');if(rk.textContent!==r){rk.textContent=r;rk.classList.remove('pop');void rk.offsetWidth;rk.classList.add('pop')}
  renderBadges();}
function updateChips(){document.querySelectorAll('.chip').forEach(c=>{const n=+c.dataset.m;c.classList.toggle('on',n===S.mission);c.classList.toggle('done',!!DONE[n]())})}
function go(n){S.mission=n;save();document.querySelectorAll('.mission').forEach((m,i)=>m.classList.toggle('on',i+1===n));
  updateChips();window.scrollTo({top:0,behavior:'smooth'});const chip=document.querySelector('.chip[data-m="'+n+'"]');chip&&chip.scrollIntoView({inline:'center',block:'nearest'});
  const v=document.getElementById('avid');if(v&&n!==1&&!v.paused)v.pause();
  setTimeout(()=>window.dispatchEvent(new Event('resize')),30);}

/* ---- AI marking (ai-mark, OCR J277 examiner) ---- */
const API=(window.GCSE_API||'https://gnxgefgjsgtqgclyvblh.supabase.co/functions/v1/ai-mark')+'/gcse/mark';
const stripH=h=>String(h).replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const CTX=(stripH(D.watch.definition)+'\n'+D.ideas.map(m=>m.heading+': '+m.learn.map(l=>stripH(l.html)).join(' ')).join('\n')+'\n'+D.flips.map(f=>stripH(f[0])+': '+stripH(f[1])).join('\n')).slice(0,5000);
S.res=S.res||{};
function showMark(id){const r=S.res[id],el=document.getElementById(id+'res');if(!el)return;if(!r){el.innerHTML='';return}
  const pct=r.marks/r.max;el.innerHTML='<div class="box '+(pct>=0.6?'learn':pct>=0.3?'warn':'bad')+'"><span class="tag">AI examiner: '+r.marks+' / '+r.max+'</span><p>'+esc(r.feedback)+'</p>'+((r.improve||[]).length?'<p style="margin:8px 0 2px"><b>To improve:</b></p><ul style="margin:0;padding-left:20px">'+r.improve.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>':'')+'</div>'}
const mkWait=el=>{if(!document.getElementById('mkw-css'))document.head.insertAdjacentHTML('beforeend','<style id="mkw-css">.mk-wait{display:inline-flex;gap:8px;align-items:center;color:#6A4AF0;font-weight:700}.mk-wait i{width:16px;height:16px;flex:0 0 auto;border:3px solid #bfd3ea;border-top-color:#6A4AF0;border-radius:50%;animation:mkspin .8s linear infinite}@keyframes mkspin{to{transform:rotate(360deg)}}</style>');let s=0;const M=['Sending your answer to the AI examiner','Reading your answer','Checking it against the mark scheme','Writing your feedback','Nearly there'];el.innerHTML='<span class="mk-wait" role="status"><i></i><span></span></span>';const sp=el.querySelector('.mk-wait span');const tick=()=>{sp.textContent=M[Math.min(4,Math.floor(s/6))]+'… '+s+'s. This usually takes 10 to 30 seconds.';s++};tick();const t=setInterval(tick,1000);return()=>{clearInterval(t);el.textContent=''}};
async function markOne(id,q,max,answer,scheme,btn){const words=String(answer||'').trim().split(/\s+/).filter(Boolean).length;const note=btn.nextElementSibling;
  if(words<3){note.textContent='Write a full answer first.';return}
  btn.disabled=true;const old=btn.textContent;btn.textContent='Marking…';const stop=mkWait(note);
  try{const r=await fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({page:'prep:'+D.slug,id,token:((window.Abity&&Abity.me())||{}).token||'',answer})});
    stop();const j=await r.json();if(!r.ok||!j.results)throw new Error(j.error||'Marking failed');
    const res=j.results[0];S.res[id]={marks:res.marks,max:res.max||max,feedback:res.feedback,improve:res.improve||[]};save();showMark(id);award(id,res.marks*5);}
  catch(err){stop();note.textContent=(err&&err.message&&!/fetch/i.test(err.message))?err.message:'The marker could not be reached. Check your connection and try again.'}
  btn.disabled=false;btn.textContent=old;}
function askHTML(id,q,m){return '<div class="box do"><span class="tag">Explain ['+m+' mark'+(m>1?'s':'')+']</span><p>'+q+'</p><textarea class="think" data-ans="'+id+'" placeholder="Use what you saw in the lab"></textarea><div class="markrow"><button class="btn small" data-mark="'+id+'">✨ Mark my answer</button><span class="muted"></span></div><div class="aires" id="'+id+'res"></div></div>'}
S.ans=S.ans||{};
function wireAsk(id,q,m,scheme){const ta=document.querySelector('[data-ans="'+id+'"]');ta.value=S.ans[id]||'';ta.oninput=()=>{S.ans[id]=ta.value;save()};showMark(id);
  document.querySelector('[data-mark="'+id+'"]').onclick=e=>markOne(id,q,m,ta.value,scheme,e.target)}

/* ---- teaching blocks ---- */
document.head.insertAdjacentHTML('beforeend','<style>'+
'.tread h3,.tvis h3{margin:.2em 0 .4em;font-size:1.12rem}.tread p{line-height:1.6;margin:.5em 0}.tread{margin:6px 0 14px}'+
'.tflow{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px;margin:8px 0}.tstep{flex:1 1 130px;background:#fff;border:2px solid var(--line);border-radius:12px;padding:10px;text-align:center;font-size:.92rem;position:relative}.tstep .e{font-size:1.9rem;display:block;margin-bottom:4px}.tarrow{align-self:center;font-size:1.4rem;color:var(--teal);font-weight:800}'+
'.tloop{text-align:center;color:var(--teal);font-weight:800;font-size:.9rem;margin-top:-2px}'+
'.tcmp{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:8px 0}.tcol{border:2px solid var(--line);border-radius:12px;padding:10px 14px;background:#fff}.tcol h4{margin:.1em 0 .4em;font-size:1.02rem}.tcol h4 .e{font-size:1.5rem;margin-right:6px}.tcol ul{margin:0;padding-left:18px}.tcol li{margin:3px 0}'+
'.tfig{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin:8px 0;background:linear-gradient(#e0f2fe,#f0fdf4);border-radius:14px;padding:12px}.tfi{text-align:center}.tfi .e{font-size:2.6rem;display:block}.tfi b{display:block;font-size:.95rem}.tfi small{color:var(--muted);font-size:.82rem;line-height:1.3;display:block}'+
'.tcase{border:2px solid #f59e0b;background:linear-gradient(135deg,#fffbeb,#fff);border-radius:14px;padding:14px 16px;margin:12px 0}.tcase .top{display:flex;gap:12px;align-items:center}.tcase .e{font-size:2.6rem}.tcase .k{font-size:.75rem;font-weight:800;letter-spacing:.08em;color:#b45309;text-transform:uppercase}.tcase h4{margin:0;font-size:1.1rem}.tcase .pl{color:var(--muted);font-size:.88rem}.tcase ul{margin:8px 0 4px;padding-left:20px}.tcase li{margin:4px 0}'+
'.tnums{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:8px 0}.tnum{background:var(--tealbg);border-radius:12px;padding:10px;text-align:center}.tnum b{display:block;font-size:1.5rem;color:var(--teal);font-family:Fredoka,system-ui}.tnum span{font-size:.85rem}'+
'.ttip{border-left:5px solid #7c3aed;background:#faf5ff;border-radius:10px;padding:10px 14px;margin:12px 0}.ttip b.k{color:#7c3aed}.tmis{border-left:5px solid var(--red);background:var(--redbg);border-radius:10px;padding:10px 14px;margin:12px 0}.tmis b.k{color:var(--red)}'+
'</style>');
function teachHTML(b){const H=b.h?'<h3>'+b.h+'</h3>':'';
  if(b.t==='read')return '<div class="tread">'+H+b.html+'</div>';
  if(b.t==='flow'||b.t==='cycle')return '<div class="tvis">'+H+'<div class="tflow">'+b.steps.map((s,i)=>(i?'<span class="tarrow">→</span>':'')+'<div class="tstep"><span class="e">'+s[0]+'</span>'+s[1]+'</div>').join('')+'</div>'+(b.t==='cycle'?'<div class="tloop">↻ and back to the start: '+(b.loop||'the cycle repeats')+'</div>':'')+'</div>';
  if(b.t==='compare')return '<div class="tvis">'+H+'<div class="tcmp">'+b.cols.map(c=>'<div class="tcol"><h4><span class="e">'+c[1]+'</span>'+c[0]+'</h4><ul>'+c[2].map(x=>'<li>'+x+'</li>').join('')+'</ul></div>').join('')+'</div></div>';
  if(b.t==='figure')return '<div class="tvis">'+H+'<div class="tfig">'+b.items.map(x=>'<div class="tfi"><span class="e">'+x[0]+'</span><b>'+x[1]+'</b><small>'+(x[2]||'')+'</small></div>').join('')+'</div></div>';
  if(b.t==='case')return '<div class="tcase"><div class="top"><span class="e">'+(b.img||'📍')+'</span><div><div class="k">Case study</div><h4>'+b.title+'</h4><div class="pl">'+(b.place||'')+'</div></div></div>'+(b.html||'')+(b.facts?'<ul>'+b.facts.map(x=>'<li>'+x+'</li>').join('')+'</ul>':'')+'</div>';
  if(b.t==='numbers')return '<div class="tvis">'+H+'<div class="tnums">'+b.items.map(x=>'<div class="tnum"><b>'+x[0]+'</b><span>'+x[1]+'</span></div>').join('')+'</div></div>';
  if(b.t==='tip')return '<div class="ttip"><b class="k">Exam tip: </b>'+b.html+'</div>';
  if(b.t==='mistake')return '<div class="tmis"><b class="k">Common mistake: </b>'+b.html+'</div>';
  return '';}
/* ---- render missions ---- */
const main=document.getElementById('main');
function head(n,h,p){return '<div class="m-head"><div class="m-badge">'+n+'</div><div><h2>'+h+'</h2><p>'+p+'</p></div></div>'}
function nav(n){return '<div class="navrow">'+(n>1?'<button class="btn alt" data-go="'+(n-1)+'">← Back</button>':'<span></span>')+(n<MIS.length?'<button class="btn" data-go="'+(n+1)+'">Next mission →</button>':'<span></span>')+'</div>'}
/* options appear in a mixed order that stays the same on every visit, so the right answer isn't always first */
function seeded(n,seed){const a=[...Array(n).keys()];let h=0;seed=String(seed)+D.slug;for(let c=0;c<seed.length;c++)h=(h*31+seed.charCodeAt(c))>>>0;
  for(let i=n-1;i>0;i--){h=(h*1103515245+12345)>>>0;const j=h%(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function choiceHTML(id,c){return '<div class="box do"><span class="tag">'+(c.tag||'Check')+'</span><p>'+c.q+'</p><div class="choices" id="'+id+'">'+seeded(c.options.length,id).map(i=>'<button class="choice" data-r="'+(i===c.answer?1:0)+'">'+c.options[i]+'</button>').join('')+'</div><div class="feedback" id="'+id+'fb"></div></div>'}
let html='';
MIS.forEach((m,i)=>{const n=i+1;html+='<section class="mission" id="m'+n+'" data-title="'+esc(m.title)+'">';
  if(m.kind==='watch'){
    html+=head(n,D.watch.heading,D.watch.sub)+'<div class="card">'+choiceHTML('m1choices',Object.assign({tag:'Predict first'},D.watch.predict))+
    '<div class="box learn"><span class="tag">Watch</span><p>'+(D.video_url?'About '+D.minutes+' minutes. ':'')+' '+(D.video_url?'Pause or rewind whenever you need to. ':'')+'Note anything you\'re unsure of to bring to the lesson.</p></div>'+
    (D.video_url?'<video id="avid" controls playsinline preload="metadata" style="width:100%;border-radius:12px;border:2px solid var(--line);background:#000;display:block"></video>'+
    '<p class="muted" style="font-size:.85rem;margin:6px 0 0">Video not playing? <a id="viddl" href="#" download="'+esc(D.title)+'.mp4">Download it</a> and open it in your video player.</p>':
    '<div class="vslot"><span class="e">🎬</span><b>The video for this topic is on its way</b><span>Until it arrives, read the missions carefully instead.</span><button class="btn small" id="vskip">I\'ve read the key idea below</button></div>')+'<div class="feedback" id="m1vfb"></div></div>'+
    '<div class="card"><h3>The definition</h3><div class="box learn"><span class="tag">Key idea</span>'+D.watch.definition+'</div>'+choiceHTML('m1def',D.watch.defcheck)+'</div>';
  }
  if(m.kind==='idea'){const M=m.m;
    html+=head(n,M.heading,M.sub)+'<div class="card">'+M.learn.map(l=>l.t?teachHTML(l):'<div class="box '+(l.warn?'warn':'learn')+'"><span class="tag">'+(l.tag||(M.learn.some(x=>x.t)?'In short':'Key idea'))+'</span>'+l.html+'</div>').join('');
    (M.checks||[]).forEach((c,j)=>{const id='i'+n+'c'+j;
      if(c.type==='choice')html+=choiceHTML(id,c);
      if(c.type==='order')html+='<div class="box do"><span class="tag">Put it in order</span><p>'+c.q+'</p><div class="seq" id="'+id+'"></div><div class="feedback" id="'+id+'fb"></div></div>';
      if(c.type==='input')html+='<div class="box do"><span class="tag">'+(c.tag||'Calculate')+'</span><p>'+c.q+'</p><input class="inline-in" id="'+id+'" inputmode="decimal" placeholder="'+(c.unit||'answer')+'"> <button class="btn small" data-inp="'+id+'">Check</button><div class="feedback" id="'+id+'fb"></div></div>';
    });
    html+='</div>';
  }
  if(m.kind==='lab')html+=head(n,'Lab','Experiment with the ideas. Change the settings, run it, and beat the challenges.')+LABS.map((L,k)=>'<div class="card xlab" id="lab'+k+'"></div>').join('');
  if(m.kind==='sort')html+=head(n,D.sort.heading,D.sort.sub||(D.sort.c?'Three ideas that are easy to mix up.':'Two ideas that are easy to mix up.'))+'<div class="card"><p>Drag each card into the right box, or tap a card and then tap a box.</p><div class="pool" id="pool"></div><div class="bins'+(D.sort.c?' three':'')+'"><div class="bin v" data-bin="A"><h3>'+D.sort.a+'</h3><div class="items"></div></div><div class="bin b" data-bin="B"><h3>'+D.sort.b+'</h3><div class="items"></div></div>'+(D.sort.c?'<div class="bin c" data-bin="C"><h3>'+D.sort.c+'</h3><div class="items"></div></div>':'')+'</div><div class="feedback" id="sortFb"></div></div>';
  if(m.kind==='quiz')html+=head(n,'Quick-fire quiz','Ten questions, 20 seconds each. Faster answers score more, and a streak boosts your points.')+'<div class="card quiz" id="quiz"></div>';
  if(m.kind==='exam')html+=head(n,'Exam questions','Exam-style questions. Your answers come with you to the lesson.')+'<div class="box do"><span class="tag">How this works</span><p>Answer every question in full sentences, as you would in the exam. Your answers save as you type. Tap how confident you feel, then press <b>Mark my answer</b>: an AI examiner gives you a mark and tells you what to add. Improve your answer and try again.</p><p>When you have finished, press <b>Copy all my answers</b> at the bottom and paste them where your teacher asks.</p></div><div id="examQs"></div><div class="card"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><input class="inline-in" id="exName" placeholder="Your name" style="width:220px"><button class="btn" id="exCopy">Copy all my answers</button><span class="muted" id="exCount"></span></div><div class="feedback" id="exFb"></div><pre class="calc" id="exOut" hidden style="white-space:pre-wrap;color:#E3E0F2"></pre></div>';
  if(m.kind==='ready')html+=head(n,'Ready for class','Lock in the key words before the lesson.')+'<div class="card"><h3>Flip all the cards</h3><div class="flips" id="flips"></div></div><div class="card"><h3>Bring this to the lesson</h3><p>'+D.think.q+'</p><textarea class="think" id="think" placeholder="Type your answer here…"></textarea><div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:8px"><button class="btn" id="thinkSave">Save my answer</button><button class="btn alt" id="thinkCopy">Copy answer</button></div><div class="feedback" id="thinkFb"></div></div><p id="finalLine" class="muted"></p>';
  html+=nav(n)+'</section>';
});
main.innerHTML=html;
document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>go(+b.dataset.go));

/* ---- chips ---- */
(function(){const nv=document.getElementById('chips');MIS.forEach((m,i)=>{const b=document.createElement('button');b.className='chip';b.dataset.m=i+1;b.innerHTML='<span class="n"><span>'+(i+1)+'</span></span>'+esc(m.title);b.onclick=()=>go(i+1);nv.appendChild(b)})})();

/* ---- choices ---- */
function wireChoice(id,key,okMsg,badMsg,always){
  document.querySelectorAll('#'+id+' .choice').forEach(b=>b.onclick=()=>{
    document.querySelectorAll('#'+id+' .choice').forEach(x=>x.classList.remove('right','wrong'));
    const ok=b.dataset.r==='1';b.classList.add(ok?'right':'wrong');fb(id+'fb',ok,ok?okMsg:badMsg);
    if(ok||always)award(key,MAXES[key]);});}
wireChoice('m1choices','m1p',D.watch.predict.right,D.watch.predict.wrong,true);
wireChoice('m1def','m1d',D.watch.defcheck.right,D.watch.defcheck.wrong);
D.ideas.forEach((M,i)=>{const n=i+2;(M.checks||[]).forEach((c,j)=>{const id='i'+n+'c'+j;
  if(c.type==='choice')wireChoice(id,id,c.right,c.wrong);
  if(c.type==='order'){let pos=0;const el=document.getElementById(id);const ord=c.shuffle||shuffle(c.steps.map((_,k)=>k));
    ord.forEach(k=>{const b=document.createElement('button');b.className='seqbtn';b.dataset.i=k;b.innerHTML=c.steps[k];
      if(has(id)){b.className='seqbtn done';b.innerHTML='<span class="num">'+(k+1)+'</span>'+c.steps[k];b.disabled=true}
      b.onclick=()=>{if(+b.dataset.i===pos){b.className='seqbtn done';b.innerHTML='<span class="num">'+(pos+1)+'</span>'+c.steps[pos];b.disabled=true;pos++;
          if(pos===c.steps.length){fb(id+'fb',true,c.done||'All in order.');award(id,30)}else fb(id+'fb',true,'Yes. What comes next?')}
        else{b.classList.remove('shake');void b.offsetWidth;b.classList.add('shake');fb(id+'fb',false,'Not yet. Think about what has to happen first.')}};
      el.appendChild(b)});
    if(has(id))fb(id+'fb',true,c.done||'All in order.');}
  if(c.type==='input'){document.querySelector('[data-inp="'+id+'"]').onclick=()=>{
    const v=num(document.getElementById(id).value).replace(/[a-z%×]+$/,'');const val=parseFloat(v);
    const ok=c.accept.some(a=>Math.abs(val-a)<=(c.tol||0)+1e-9);
    if(ok){fb(id+'fb',true,c.right);award(id,20)}else{const hint=(c.hints||[]).find(h=>Math.abs(val-h[0])<1e-9);fb(id+'fb',false,hint?hint[1]:c.wrong)}}}
})});

/* ---- video ---- */
const avid=document.getElementById('avid')||document.createElement('video');
if(!D.video_url){const vs=document.getElementById('vskip');vs.onclick=()=>{award('m1v',30);fb('m1vfb',true,'Done. Now check the definition below.')}}
(function(){if(!D.video_url)return;if(D.video_url){avid.src=D.video_url;document.getElementById('viddl').href=D.video_url;avid.addEventListener('error',()=>fb('m1vfb',false,'The video would not load. Check your connection, or use the download link.'));return}
  try{const b64=document.getElementById('vdata').textContent.replace(/\s+/g,'');const bin=atob(b64),n=bin.length,u=new Uint8Array(n);
  for(let i=0;i<n;i++)u[i]=bin.charCodeAt(i);const url=URL.createObjectURL(new Blob([u],{type:'video/mp4'}));avid.src=url;document.getElementById('viddl').href=url;}
  catch(e){fb('m1vfb',false,'This browser could not load the video. Try Chrome, Edge or Safari.')}
  avid.addEventListener('error',()=>fb('m1vfb',false,'The video would not play here. Use the download link, or open this page in Chrome, Edge or Safari.'));})();
function vidDone(){if(!has('m1v')){award('m1v',30);fb('m1vfb',true,'Video watched. Now check the definition below.')}}
avid.addEventListener('ended',vidDone);
avid.addEventListener('timeupdate',()=>{if(avid.duration&&avid.currentTime/avid.duration>0.9)vidDone()});
if(has('m1v'))fb('m1vfb',true,D.video_url?'Video watched. You can rewatch it any time.':'Done.');

/* ---- sort ---- */
const CARDS=D.sort.cards;let sortState=CARDS.map(()=>({placed:false,wrong:false}));
if(Array.isArray(S.sort)&&S.sort.length===CARDS.length)sortState=S.sort;
const pool=document.getElementById('pool');
function buildSort(){pool.innerHTML='';document.querySelectorAll('.bin .items').forEach(b=>b.innerHTML='');
  CARDS.forEach((c,i)=>{const d=document.createElement('div');d.className='scard';d.dataset.i=i;d.innerHTML=c[0];
    if(sortState[i].placed){d.className='scard placed';d.innerHTML=c[0]+'<small>'+c[2]+'</small>';document.querySelector('.bin[data-bin="'+c[1]+'"] .items').appendChild(d)}
    else{pool.appendChild(d);d.addEventListener('pointerdown',e=>startDrag(e,d))}});
  if(!pool.children.length)pool.innerHTML='<span class="muted">All sorted.</span>';}
let picked=null,dragS=null;
function startDrag(e,card){e.preventDefault();const r=card.getBoundingClientRect();
  dragS={card,x0:e.clientX,y0:e.clientY,dx:e.clientX-r.left,dy:e.clientY-r.top,ghost:null};
  try{card.setPointerCapture(e.pointerId)}catch(err){}
  card.onpointermove=ev=>{if(!dragS)return;const m=Math.hypot(ev.clientX-dragS.x0,ev.clientY-dragS.y0);
    if(!dragS.ghost&&m>6){const g=card.cloneNode(true);g.classList.add('ghost');g.style.width=r.width+'px';document.body.appendChild(g);dragS.ghost=g;card.style.opacity=.3}
    if(dragS.ghost){dragS.ghost.style.transform='translate('+(ev.clientX-dragS.dx)+'px,'+(ev.clientY-dragS.dy)+'px)';
      document.querySelectorAll('.bin').forEach(b=>b.classList.remove('over'));const t=document.elementFromPoint(ev.clientX,ev.clientY);const bin=t&&t.closest('.bin');if(bin)bin.classList.add('over')}};
  card.onpointerup=ev=>{const s=dragS;dragS=null;card.onpointermove=card.onpointerup=null;card.style.opacity='';
    document.querySelectorAll('.bin').forEach(b=>b.classList.remove('over'));
    if(s&&s.ghost){s.ghost.remove();const t=document.elementFromPoint(ev.clientX,ev.clientY);const bin=t&&t.closest('.bin');if(bin)place(+card.dataset.i,bin.dataset.bin,card)}
    else{document.querySelectorAll('.scard.picked').forEach(x=>x.classList.remove('picked'));if(picked===card){picked=null}else{picked=card;card.classList.add('picked')}}};}
document.querySelectorAll('.bin').forEach(b=>b.addEventListener('click',()=>{if(picked){const c=picked;picked=null;place(+c.dataset.i,b.dataset.bin,c)}}));
function place(i,bin,el){const f=document.getElementById('sortFb');
  if(CARDS[i][1]===bin){sortState[i].placed=true;f.className='feedback ok';f.innerHTML='✓ '+CARDS[i][2];S.sort=sortState;save();buildSort();
    if(sortState.every(s=>s.placed)){const n=sortState.filter(s=>!s.wrong).length;award('sort',n*10);f.textContent='All sorted. '+n+' of '+CARDS.length+' correct on the first go.'}}
  else{sortState[i].wrong=true;S.sort=sortState;save();el.classList.remove('picked','shake');void el.offsetWidth;el.classList.add('shake');f.className='feedback bad';f.innerHTML='Not that box. '+(D.sort.hint||'')}}
buildSort();

/* ---- quiz ---- */
const QS=D.quiz;let qi=0,qScore=0,qRight=0,streak=0,qTimer=null,qLeft=20,qOrder=[];const quizEl=document.getElementById('quiz');
function quizStart(){quizEl.innerHTML='<div style="text-align:center"><div class="bigscore">⚡</div><p>'+QS.length+' questions on everything so far.</p>'+(S.quizBest!=null?'<p class="muted">Best so far: '+S.quizBest+' / '+QS.length+' correct</p>':'')+'<button class="btn" id="qgo">Start the quiz</button></div>';
  document.getElementById('qgo').onclick=()=>{qi=0;qScore=0;qRight=0;streak=0;qOrder=shuffle(QS.map((_,i)=>i));quizQ()};}
function quizQ(){const q=QS[qOrder[qi]];const opts=shuffle(q[1].map((t,i)=>[t,i===0]));qLeft=20;
  quizEl.innerHTML='<div class="qhud"><span>Question '+(qi+1)+' / '+QS.length+'</span><span class="streak">'+(streak>1?'🔥 Streak ×'+streak:'')+'</span><span>'+qScore+' pts</span></div><div class="timer"><i id="qt"></i></div><div class="qtext">'+q[0]+'</div><div class="qopts">'+opts.map(o=>'<button class="qopt" data-r="'+(o[1]?1:0)+'">'+o[0]+'</button>').join('')+'</div><div id="qexp"></div>';
  quizEl.querySelectorAll('.qopt').forEach(b=>b.onclick=()=>answer(b));
  const bar=document.getElementById('qt');clearInterval(qTimer);const t0=Date.now();
  qTimer=setInterval(()=>{qLeft=Math.max(0,20-(Date.now()-t0)/1000);bar.style.width=(qLeft/20*100)+'%';if(qLeft<=0)answer(null)},100);}
function answer(b){clearInterval(qTimer);const q=QS[qOrder[qi]];const right=b&&b.dataset.r==='1';
  quizEl.querySelectorAll('.qopt').forEach(x=>{x.disabled=true;if(x.dataset.r==='1')x.classList.add('right')});if(b&&!right)b.classList.add('wrong');
  let msg;if(right){streak++;const pts=Math.round((100+qLeft*5)*(1+0.1*(streak-1)));qScore+=pts;qRight++;msg='<b style="color:var(--green)">Correct, +'+pts+' points.</b> '}
  else{streak=0;msg='<b style="color:var(--red)">'+(b?'Not this time.':'Out of time.')+'</b> '}
  document.getElementById('qexp').innerHTML='<div class="box learn qexp">'+msg+q[2]+'</div><button class="btn" id="qnext">'+(qi<QS.length-1?'Next question →':'See my score')+'</button>';
  quizEl.querySelector('.qhud span:last-child').textContent=qScore+' pts';
  document.getElementById('qnext').onclick=()=>{qi++;if(qi<QS.length)quizQ();else quizEnd()};}
function quizEnd(){S.quizDone=true;S.quizBest=Math.max(S.quizBest||0,qRight);save();award('quiz',qRight*15);updateChips();
  quizEl.innerHTML='<div style="text-align:center"><p>You scored</p><div class="bigscore">'+qScore+' pts</div><p><b>'+qRight+' / '+QS.length+'</b> correct</p><p class="muted">'+(qRight===QS.length?'Full marks.':qRight>=7?'Strong. Have one more go to clear up the ones you missed.':'Look back over the missions, then try again.')+'</p><button class="btn" id="qagain">Play again</button></div>';
  document.getElementById('qagain').onclick=quizStart;}
quizStart();

/* ---- exam ---- */
const EXQ=D.exam;S.ex=S.ex||{};
document.getElementById('examQs').innerHTML=EXQ.map((x,i)=>'<div class="exq" data-q="q'+i+'"><div class="qn"><b>Question '+(i+1)+'</b><span class="mk">['+x.m+' mark'+(x.m>1?'s':'')+']</span></div><p>'+x.q+'</p><textarea data-q="q'+i+'" placeholder="'+(x.calc?'Show your working, then your final answer':'Type your answer')+'"></textarea><div class="conf">How sure are you? <button data-c="1">😬 Guessing</button><button data-c="2">🤔 Fairly sure</button><button data-c="3">😎 Certain</button></div><div class="markrow"><button class="btn small" data-mark="exm'+i+'">✨ Mark my answer</button><span class="muted"></span></div><div class="aires" id="exm'+i+'res"></div></div>').join('');
function exRefresh(){let n=0;EXQ.forEach((x,i)=>{const id='q'+i,d=S.ex[id]||{};const card=document.querySelector('.exq[data-q="'+id+'"]');
    const ok=(d.a||'').trim().split(/\s+/).filter(Boolean).length>=(x.calc?2:5);if(ok)n++;card.classList.toggle('answered',ok);
    card.querySelectorAll('.conf button').forEach(b=>b.classList.toggle('on',+b.dataset.c===d.c))});
  document.getElementById('exCount').textContent=n+' of '+EXQ.length+' answered';if(n)award('exam',n*10);return n;}
document.querySelectorAll('#examQs textarea').forEach(t=>{const d=S.ex[t.dataset.q]||{};t.value=d.a||'';
  t.addEventListener('input',()=>{S.ex[t.dataset.q]=Object.assign(S.ex[t.dataset.q]||{},{a:t.value});save();clearTimeout(t._t);t._t=setTimeout(exRefresh,600)})});
document.querySelectorAll('#examQs .conf button').forEach(b=>b.onclick=()=>{const q=b.closest('.exq').dataset.q;S.ex[q]=Object.assign(S.ex[q]||{},{c:+b.dataset.c});save();exRefresh()});
const exName=document.getElementById('exName');exName.value=S.exName||'';exName.addEventListener('input',()=>{S.exName=exName.value;save()});
document.getElementById('exCopy').onclick=()=>{const n=exRefresh();const f=document.getElementById('exFb');const C=['not set','guessing','fairly sure','certain'];
  const strip=h=>h.replace(/<[^>]+>/g,'');
  const txt=D.title+' pre-learning: exam questions\nName: '+(exName.value||'(no name)')+'\n\n'+EXQ.map((x,i)=>{const d=S.ex['q'+i]||{};return 'Q'+(i+1)+' ['+x.m+'] ('+C[d.c||0]+') '+strip(x.q)+'\n'+((d.a||'').trim()||'(blank)')}).join('\n\n');
  const out=document.getElementById('exOut');out.textContent=txt;out.hidden=false;
  const done=()=>{f.className='feedback ok';f.textContent='Copied. '+(n<EXQ.length?'You still have '+(EXQ.length-n)+' to answer. ':'')+(exName.value?'':'Add your name before you paste it.')};
  try{navigator.clipboard.writeText(txt).then(done,()=>{f.className='feedback bad';f.textContent='Copying was blocked. Select the text below and copy it yourself.'})}catch(e){f.className='feedback bad';f.textContent='Copying was blocked. Select the text below and copy it yourself.'}};
exRefresh();
EXQ.forEach((x,i)=>{const id='exm'+i;showMark(id);document.querySelector('[data-mark="'+id+'"]').onclick=async e=>{
  const ta=document.querySelector('#examQs textarea[data-q="q'+i+'"]');await markOne(id,x.q,x.m,ta.value,x.scheme,e.target)}});

/* ---- ready ---- */
const flipped=new Set(S.flipped||[]);
document.getElementById('flips').innerHTML=D.flips.map((f,i)=>'<button class="flip" data-i="'+i+'"><div class="in"><div class="f">'+f[0]+'</div><div class="b">'+f[1]+'</div></div></button>').join('');
document.querySelectorAll('.flip').forEach(b=>b.onclick=()=>{b.classList.toggle('on');flipped.add(+b.dataset.i);S.flipped=[...flipped];save();if(flipped.size===D.flips.length)award('flips',20)});
const think=document.getElementById('think');think.value=S.think||'';
document.getElementById('thinkSave').onclick=()=>{S.think=think.value;save();const f=document.getElementById('thinkFb');const words=think.value.trim().split(/\s+/).filter(Boolean).length;
  const keys=D.think.keys.filter(k=>think.value.toLowerCase().includes(k));
  if(words<15){f.className='feedback bad';f.textContent='Saved, but it is a bit short. Aim for two or three full sentences.';return}
  f.className='feedback ok';f.textContent='Saved. Key ideas spotted: '+(keys.length?keys.join(', '):'none yet, so try adding some key words')+'. Bring this to the lesson.';
  if(keys.length>=2)award('think',30);};
document.getElementById('thinkCopy').onclick=e=>{try{navigator.clipboard.writeText(think.value).then(()=>{e.target.textContent='Copied';setTimeout(()=>e.target.textContent='Copy answer',1200)})}catch(err){think.select()}};
function renderBadges(){const el=document.getElementById('badges');if(!el)return;
  el.innerHTML=MIS.map((m,i)=>'<span class="badge'+(DONE[i+1]()?' got':'')+'">'+(BADGE_ICONS[i]||'⭐')+' '+esc(m.title)+'</span>').join('');
  const n=MIS.filter((m,i)=>DONE[i+1]()).length;
  document.getElementById('finalLine').textContent=n===MIS.length?'All '+MIS.length+' missions complete. You are ready for the lesson.':n+' of '+MIS.length+' missions complete. Use the tabs at the top to go back to any you missed.';}
document.getElementById('resetAll').onclick=e=>{if(e.target.dataset.arm!=='1'){e.target.dataset.arm='1';e.target.textContent='Click again to wipe all progress';setTimeout(()=>{e.target.dataset.arm='';e.target.textContent='Start again from zero'},3000);return}
  try{localStorage.removeItem(KEY)}catch(err){}location.reload();};
/* ---- labs ---- */
document.head.insertAdjacentHTML('beforeend','<style>'+
'.markrow{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:8px}.aires .box{margin-top:10px}.box.bad{background:var(--redbg);border-left:4px solid var(--red)}'+
'.xlab h3{margin-top:0}.ctls{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px 18px;margin:10px 0}'+
'.ctl{display:flex;flex-direction:column;gap:4px;font-size:.92rem}.ctl b{color:var(--teal)}.ctl input{width:100%;accent-color:var(--teal)}'+
'.labcv{width:100%;height:auto;border:2px solid var(--line);border-radius:12px;background:#fff;display:block;touch-action:manipulation}'+
'.readouts{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.ro{background:var(--tealbg);border:1px solid var(--line);border-radius:10px;padding:6px 10px;font-size:.9rem}.ro b{display:block;font-size:1.05rem}'+
'.chal{list-style:none;padding:0;margin:8px 0}.chal li{padding:8px 10px;border:2px dashed var(--line);border-radius:10px;margin:6px 0}.chal li.won{border:2px solid var(--green);background:var(--greenbg)}.chal li.won:before{content:"✅ "}.chal li:not(.won):before{content:"🎯 "}'+
'.btnrow{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.qtab{width:100%;border-collapse:collapse;font-size:.85rem;margin-top:8px}.qtab td,.qtab th{border:1px solid var(--line);padding:3px 6px;text-align:center}.qwrap{max-height:220px;overflow:auto}'+
'.meters{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;margin-bottom:10px}.meter{font-size:.85rem}.meter span{display:block;font-weight:700}.meter b{font-size:.85rem}.mtr{height:10px;background:#E3E0F2;border-radius:6px;overflow:hidden;margin:3px 0}.mtr i{display:block;height:100%;transition:width .6s}'+'.scene-art{font-size:3.2rem;text-align:center;padding:10px;background:linear-gradient(#e0f2fe,#f0fdf4);border-radius:14px;margin:6px 0;letter-spacing:.15em}.sbody{font-size:1.02rem}.schoices{display:grid;gap:8px;margin-top:10px}.sch{text-align:left}.chg{display:inline-block;padding:2px 8px;border-radius:8px;margin:2px;font-weight:700;font-size:.85rem}.chg.up{background:var(--greenbg);color:var(--green)}.chg.down{background:var(--redbg);color:var(--red)}.labcv.scene{border-color:#bae6fd}'+'</style>');
S.lab=S.lab||{};
const COLS={water:'#2563eb',green:'#16a34a',red:'#dc2626',orange:'#ea580c',purple:'#7c3aed',teal:'#0d9488',yellow:'#ca8a04',grey:'#64748b',brown:'#92400e',pink:'#db2777'};
const col=c=>COLS[c]||c||'#2563eb';
const H={min:a=>Math.min(...a),max:a=>Math.max(...a),last:a=>a[a.length-1],sum:a=>a.reduce((x,y)=>x+y,0),mean:a=>a.reduce((x,y)=>x+y,0)/a.length};
const fmt=v=>{if(typeof v!=='number'||!isFinite(v))return String(v);const a=Math.abs(v);if(a===0)return '0';if(a<0.001)return v.toExponential(1).replace('e','×10^');if(a<1)return String(+v.toPrecision(2));return a>=1000?Math.round(v).toLocaleString('en-GB'):a>=100?v.toFixed(0):a>=10?v.toFixed(1):v.toFixed(2)};
function chalHTML(L,k){return (L.challenges||[]).length?'<h4>Challenges</h4><ul class="chal">'+L.challenges.map((c,j)=>'<li id="lab'+k+'c'+j+'li"'+(has('lab'+k+'c'+j)?' class="won"':'')+'>'+c.text+'</li>').join('')+'</ul>':''}
function winChal(k,j){const id='lab'+k+'c'+j;const li=document.getElementById(id+'li');if(li&&!li.classList.contains('won')){li.classList.add('won');award(id,25)}}
function setupCanvas(cv,w,h){const r=window.devicePixelRatio||1;cv.width=w*r;cv.height=h*r;const g=cv.getContext('2d');g.setTransform(r,0,0,r,0,0);return g}
/* line chart: series [{label,color,data:[]}], x values array */
function drawChart(g,W,Hh,xs,series,opt,upto){if(opt.log){series=series.map(s=>Object.assign({},s,{data:s.data.map(v=>Math.log10(Math.max(v,opt.logmin||1e-3)))}));opt=Object.assign({},opt,{ymax:opt.ymax!=null?Math.log10(opt.ymax):undefined,ymin:Math.log10(opt.logmin||1e-3),lines:(opt.lines||[]).map(l=>Object.assign({},l,{y:Math.log10(l.y)})),tick:v=>fmt(Math.pow(10,v)),log:0})}g.clearRect(0,0,W,Hh);const L=56,R=14,T=30,B=40,pw=W-L-R,ph=Hh-T-B;
  let ymax=opt.ymax;if(ymax==null){ymax=0;series.forEach(s=>s.data.forEach(v=>{if(isFinite(v))ymax=Math.max(ymax,v)}));ymax=ymax*1.1||1}
  const ymin=opt.ymin||0;const x0=xs[0],x1=xs[xs.length-1]||1;
  const X=x=>L+(x-x0)/((x1-x0)||1)*pw,Y=y=>T+ph-(Math.max(ymin,Math.min(ymax,y))-ymin)/(ymax-ymin)*ph;
  g.font='13px system-ui,sans-serif';g.strokeStyle='#E3E0F2';g.fillStyle='#64748b';g.lineWidth=1;
  for(let i=0;i<=5;i++){const v=ymin+(ymax-ymin)*i/5,y=Y(v);g.beginPath();g.moveTo(L,y);g.lineTo(L+pw,y);g.stroke();g.textAlign='right';g.fillText(opt.tick?opt.tick(v):fmt(v),L-6,y+4)}
  for(let i=0;i<=5;i++){const v=x0+(x1-x0)*i/5;g.textAlign='center';g.fillText(fmt(v),X(v),T+ph+16)}
  g.fillText(opt.xlabel||'',L+pw/2,Hh-6);g.save();g.translate(14,T+ph/2);g.rotate(-Math.PI/2);g.fillText(opt.ylabel||'',0,0);g.restore();
  (opt.lines||[]).forEach(l=>{g.strokeStyle=col(l.color||'grey');g.setLineDash([6,5]);g.beginPath();g.moveTo(L,Y(l.y));g.lineTo(L+pw,Y(l.y));g.stroke();g.setLineDash([]);g.fillStyle=col(l.color||'grey');g.textAlign='left';g.fillText(l.label,L+6,Y(l.y)-5)});
  const n=Math.max(1,Math.round(upto*(xs.length-1)));
  series.forEach(s=>{g.strokeStyle=col(s.color);g.lineWidth=3;g.beginPath();for(let i=0;i<=n&&i<s.data.length;i++){const px=X(xs[i]),py=Y(s.data[i]);i?g.lineTo(px,py):g.moveTo(px,py)}g.stroke()});
  let lx=L;g.textAlign='left';series.forEach(s=>{g.fillStyle=col(s.color);g.fillRect(lx,8,14,10);g.fillStyle='#1B1830';g.fillText(s.label,lx+18,17);lx+=g.measureText(s.label).width+36});}

/* scene helpers available to each lab's draw code as X */
const X={
  rng:seed=>{let a=(seed*2654435761)>>>0;return()=>{a=(a*1664525+1013904223)>>>0;return a/4294967296}},
  mix:(c1,c2,u)=>{u=isFinite(u)?Math.max(0,Math.min(1,u)):0;const h=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));const A=h(c1),B=h(c2);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*u)).join(',')+')'},
  emoji:(g,t,x,y,size,opt)=>{opt=opt||{};g.save();g.globalAlpha=opt.alpha==null?1:opt.alpha;g.translate(x,y);if(opt.flip)g.scale(-1,1);if(opt.rot)g.rotate(opt.rot);g.font=size+'px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,0);g.restore()},
  rect:(g,x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},
  circle:(g,x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,Math.max(0,r),0,6.283);g.fill()},
  grad:(g,x,y,w,h,c1,c2)=>{const gr=g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(x,y,w,h)},
  text:(g,t,x,y,opt)=>{opt=opt||{};g.save();g.font=(opt.bold?'700 ':'')+(opt.size||14)+'px system-ui,sans-serif';g.textAlign=opt.align||'left';g.textBaseline='middle';
    if(opt.bg){const w=g.measureText(t).width;g.fillStyle=opt.bg;const x0=opt.align==='center'?x-w/2:opt.align==='right'?x-w:x;g.fillRect(x0-6,y-(opt.size||14)*0.75,w+12,(opt.size||14)*1.5)}
    g.fillStyle=opt.color||'#1B1830';g.fillText(t,x,y);g.restore()},
  bar:(g,x,y,w,h,u,c,label)=>{g.fillStyle='rgba(255,255,255,.85)';g.fillRect(x,y,w,h);g.fillStyle=c;g.fillRect(x,y,w*Math.max(0,Math.min(1,u)),h);g.strokeStyle='#334155';g.lineWidth=1;g.strokeRect(x,y,w,h);if(label)X.text(g,label,x+4,y+h/2,{size:11,bold:1})},
  wave:(g,y,W,f,c,amp)=>{g.fillStyle=c;g.beginPath();g.moveTo(0,y);for(let x=0;x<=W;x+=8)g.lineTo(x,y+Math.sin(x/30+f/20)*(amp||3));g.lineTo(W,y+400);g.lineTo(0,y+400);g.fill()}
};
function buildModelLab(L,k){const root=document.getElementById('lab'+k);const st=S.lab[k]=S.lab[k]||{};const SC=!!L.scene;
  root.innerHTML='<h3>'+(L.icon||'🔬')+' '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">The set-up</span>'+L.intro+'</div>':'')+
    (SC?'<canvas class="labcv scene" id="lab'+k+'sc"></canvas><div class="btnrow" style="align-items:center"><button class="btn" id="lab'+k+'run">▶ Run</button><input type="range" id="lab'+k+'scrub" min="0" max="'+L.steps+'" value="0" style="flex:1;min-width:120px;accent-color:var(--teal)"><b id="lab'+k+'time" style="min-width:90px;text-align:right"></b></div>':'')+
    '<div class="ctls">'+L.controls.map(c=>'<label class="ctl"><span>'+c.label+': <b id="lab'+k+c.id+'v"></b></span><input type="range" id="lab'+k+c.id+'" min="'+c.min+'" max="'+c.max+'" step="'+(c.step||1)+'"></label>').join('')+'</div>'+
    '<div class="btnrow">'+(SC?'':'<button class="btn" id="lab'+k+'run">▶ Run</button>')+'<button class="btn alt" id="lab'+k+'reset">Reset settings</button>'+(SC?'<button class="btn alt" id="lab'+k+'gt">📈 Show the graph</button>':'')+'</div>'+
    '<canvas class="labcv" id="lab'+k+'cv"'+(SC?' style="display:none"':'')+'></canvas><div class="readouts" id="lab'+k+'ro"></div><div class="feedback" id="lab'+k+'fb"></div>'+chalHTML(L,k)+
    (L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  const initF=new Function('p',L.init),stepF=new Function('p','s','t',L.step);
  const sceneF=SC?new Function('g','W','H','s','p','t','f','X','fmt','h',L.scene):null;
  const tests=(L.challenges||[]).map(c=>new Function('h','p','min','max','last','sum','mean','return ('+c.test+')'));
  const reads=(L.readouts||[]).map(r=>new Function('h','p','min','max','last','sum','mean','fmt','return ('+r.expr+')'));
  const ins={};L.controls.forEach(c=>{const el=document.getElementById('lab'+k+c.id);ins[c.id]=el;el.value=(st.p&&st.p[c.id]!=null)?st.p[c.id]:c.value;
    const show=()=>{document.getElementById('lab'+k+c.id+'v').textContent=(c.fmt?c.fmt.replace('{}',el.value):el.value+(c.unit||''))};show();el.oninput=()=>{show();st.p=params();save();if(SC&&!playing){last=simulate(params());ti=+scrub.value;}}});
  const params=()=>{const p={};L.controls.forEach(c=>p[c.id]=parseFloat(ins[c.id].value));return p};
  const cv=document.getElementById('lab'+k+'cv');let W=0,Hh=0,g=null;
  const scv=SC?document.getElementById('lab'+k+'sc'):null;let SW=0,SH=0,sg=null;
  const size=()=>{W=root.clientWidth>120?Math.min(860,root.clientWidth-8):700;Hh=Math.round(W*0.5);cv.style.height=Hh+'px';g=setupCanvas(cv,W,Hh);
    if(SC){SW=W;SH=Math.round(W*(L.sceneH||0.56));scv.style.height=SH+'px';sg=setupCanvas(scv,SW,SH)}};
  let last=null,ti=0,playing=false,frame=0;
  const scrub=SC?document.getElementById('lab'+k+'scrub'):null,tlab=SC?document.getElementById('lab'+k+'time'):null;
  function simulate(p){let s=initF(p);const hist={},xs=[];const rec=(t)=>{xs.push((L.x0||0)+t*(L.dx||1));for(const key in s)if(typeof s[key]==='number')(hist[key]=hist[key]||[]).push(s[key])};
    rec(0);for(let t=1;t<=L.steps;t++){s=stepF(p,Object.assign({},s),t)||s;rec(t)}return {hist,xs}}
  function stateAt(r,x){const i=Math.floor(x),j=Math.min(L.steps,i+1),u=x-i,o={};for(const key in r.hist){const a=r.hist[key][i],b=r.hist[key][j];o[key]=a+(b-a)*u}return o}
  function draw(r,upto){const series=L.series.map(se=>({label:se.label,color:se.color,data:r.hist[se.key]||[]}));drawChart(g,W,Hh,r.xs,series,{xlabel:L.xlabel,ylabel:L.ylabel,ymax:L.ymax,ymin:L.ymin,lines:L.lines,log:L.log,logmin:L.logmin},upto)}
  function drawScene(){if(!SC||!last)return;const p=params();const sx=stateAt(last,Math.min(ti,L.steps));sg.clearRect(0,0,SW,SH);
    try{sceneF(sg,SW,SH,sx,p,ti,frame,X,fmt,last.hist)}catch(e){console.error(e)}
    const xv=(L.x0||0)+ti*(L.dx||1);tlab.textContent=(L.tlabel||'')+' '+(Math.abs(L.dx||1)<1?xv.toFixed(1):Math.round(xv))+(L.tunit||'');scrub.value=Math.round(ti)}
  if(SC){(function loop(){frame++;if(scv.offsetParent!==null)drawScene();requestAnimationFrame(loop)})();
    scrub.oninput=()=>{playing=false;ti=+scrub.value;draw(last,ti/L.steps)};
    document.getElementById('lab'+k+'gt').onclick=e=>{const show=cv.style.display==='none';cv.style.display=show?'block':'none';e.target.textContent=show?'📈 Hide the graph':'📈 Show the graph';if(show){size();last&&draw(last,1);cv.scrollIntoView({behavior:'smooth',block:'nearest'})}}}
  function finish(r,p){document.getElementById('lab'+k+'ro').innerHTML=reads.map((f,i)=>{let v;try{v=f(r.hist,p,H.min,H.max,H.last,H.sum,H.mean,fmt)}catch(e){v='–'}return '<div class="ro">'+L.readouts[i].label+'<b>'+v+'</b></div>'}).join('');
      const won=[];tests.forEach((f,j)=>{let ok=false;try{ok=!!f(r.hist,p,H.min,H.max,H.last,H.sum,H.mean)}catch(e){}if(ok){won.push(j);winChal(k,j)}});
      const fbx=document.getElementById('lab'+k+'fb');if(won.length){fbx.className='feedback ok';fbx.textContent='Challenge complete: '+won.map(j=>'#'+(j+1)).join(', ')+'.'}else{fbx.className='feedback';fbx.textContent=L.nudge||'Change the settings and run it again.'}}
  function run(anim){const p=params();const r=simulate(p);last=r;st.p=p;save();
    if(!anim){ti=SC?0:L.steps;draw(r,1);if(!SC)finish(r,p);return}
    const t0=performance.now(),dur=SC?(L.sceneDur||7000):(L.dur||1800);playing=true;
    (function fr(now){if(!playing&&SC)return;const u=Math.min(1,(now-t0)/dur);ti=u*L.steps;draw(r,u);if(u<1)requestAnimationFrame(fr);else{playing=false;finish(r,p)}})(t0);}
  document.getElementById('lab'+k+'run').onclick=()=>run(true);
  document.getElementById('lab'+k+'reset').onclick=()=>{L.controls.forEach(c=>{ins[c.id].value=c.value;ins[c.id].oninput()});run(true)};
  size();run(false);window.addEventListener('resize',()=>{size();last&&draw(last,1)});
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));}

/* field labs: a virtual meadow. mode 'quadrat' or 'recapture' */
function rng(seed){let a=seed>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function placeOrganisms(L,R){const FW=L.w||40,FH=L.h||25,all=[];
  L.species.forEach((sp,si)=>{let n=0;const centres=[];for(let i=0;i<(sp.clumps||6);i++)centres.push([R()*FW,R()*FH]);
    while(n<sp.n){let x,y;
      if(sp.dist==='clumped'){const c=centres[Math.floor(R()*centres.length)];const a=R()*6.283,d=Math.sqrt(-2*Math.log(R()+1e-9))*(sp.spread||2.5);x=c[0]+Math.cos(a)*d;y=c[1]+Math.sin(a)*d}
      else{x=R()*FW;y=R()*FH}
      if(x<0||y<0||x>=FW||y>=FH)continue;
      if(sp.dist==='gx'&&R()>x/FW)continue;if(sp.dist==='gx-'&&R()>1-x/FW)continue;
      all.push({x,y,s:si});n++}});return all}
function buildFieldLab(L,k){const root=document.getElementById('lab'+k);const st=S.lab[k]=S.lab[k]||{};const FW=L.w||40,FH=L.h||25,q=L.q||1;
  const R=rng(L.seed||7);const orgs=placeOrganisms(L,R);
  root.innerHTML='<h3>🔬 '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">The set-up</span>'+L.intro+'</div>':'')+
    '<canvas class="labcv" id="lab'+k+'cv"></canvas><div class="btnrow" id="lab'+k+'btns"></div><div class="readouts" id="lab'+k+'ro"></div><div class="feedback" id="lab'+k+'fb"></div><div id="lab'+k+'extra"></div>'+chalHTML(L,k)+
    (L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  const cv=document.getElementById('lab'+k+'cv');let W=0,Hh=0,g=null,sc=1;
  const size=()=>{W=root.clientWidth>120?Math.min(860,root.clientWidth-8):700;sc=W/FW;Hh=Math.round(FH*sc);cv.style.height=Hh+'px';g=setupCanvas(cv,W,Hh)};
  const fbk=(ok,t)=>{const f=document.getElementById('lab'+k+'fb');f.className='feedback'+(ok===true?' ok':ok===false?' bad':'');f.innerHTML=t};
  const btns=document.getElementById('lab'+k+'btns'),ro=document.getElementById('lab'+k+'ro'),extra=document.getElementById('lab'+k+'extra');
  const addBtn=(t,fn,alt)=>{const b=document.createElement('button');b.className='btn small'+(alt?' alt':'');b.textContent=t;b.onclick=fn;btns.appendChild(b);return b};
  function bg(){g.fillStyle=L.ground||'#dcfce7';g.fillRect(0,0,W,Hh);g.strokeStyle='rgba(22,101,52,.12)';g.lineWidth=1;for(let x=0;x<=FW;x+=5){g.beginPath();g.moveTo(x*sc,0);g.lineTo(x*sc,Hh);g.stroke()}for(let y=0;y<=FH;y+=5){g.beginPath();g.moveTo(0,y*sc);g.lineTo(W,y*sc);g.stroke()}
    g.fillStyle='#166534';g.font='11px system-ui';g.fillText('0',3,Hh-3);g.textAlign='right';g.fillText(FW+' m',W-3,Hh-3);g.textAlign='left'}
  function dot(o,c,r){g.fillStyle=c;g.beginPath();g.arc(o.x*sc,o.y*sc,r||Math.max(1.6,sc*0.09),0,6.283);g.fill()}
  if(L.mode==='quadrat'){
    st.Q=st.Q||[];const names=L.species.map(s=>s.name);
    const count=(x,y)=>{const c=names.map(()=>0);orgs.forEach(o=>{if(o.x>=x&&o.x<x+q&&o.y>=y&&o.y<y+q)c[o.s]++});return c};
    const add=(x,y,how)=>{x=Math.max(0,Math.min(FW-q,x));y=Math.max(0,Math.min(FH-q,y));st.Q.push({x,y,how,c:count(x,y)});save();render()};
    const ctx=()=>{const Q=st.Q,nr=Q.filter(z=>z.how==='random').length,nt=Q.filter(z=>z.how==='transect').length;
      const est=(name,how)=>{const i=names.indexOf(name);const QQ=how?Q.filter(z=>z.how===how):Q;return QQ.length?QQ.reduce((a,z)=>a+z.c[i],0)/QQ.length/(q*q):0};
      const truth=name=>{const i=names.indexOf(name);return orgs.filter(o=>o.s===i).length/(FW*FH)};
      const freq=(name,how)=>{const i=names.indexOf(name);const QQ=how?Q.filter(z=>z.how===how):Q;return QQ.length?100*QQ.filter(z=>z.c[i]>0).length/QQ.length:0};
      const tot=names.map((_,i)=>Q.reduce((x,z)=>x+z.c[i],0));const N=tot.reduce((x,y)=>x+y,0);const sd=tot.reduce((x,n)=>x+n*(n-1),0);const simpson=sd>0?N*(N-1)/sd:0;
      const allc=names.map((_,i)=>orgs.filter(o=>o.s===i).length);const AN=allc.reduce((x,y)=>x+y,0);const tsimp=AN*(AN-1)/allc.reduce((x,n)=>x+n*(n-1),0);
      return {Q,nr,nt,est,truth,freq,simpson,tsimp,err:(name,how)=>Math.abs(est(name,how)-truth(name))/truth(name)}};
    const tests=(L.challenges||[]).map(c=>new Function('c','return ('+c.test+')'));
    function render(){bg();orgs.forEach(o=>dot(o,col(L.species[o.s].color)));
      g.lineWidth=2;st.Q.forEach((z,i)=>{g.strokeStyle=z.how==='transect'?'#7c3aed':z.how==='random'?'#1B1830':'#ea580c';g.strokeRect(z.x*sc,z.y*sc,q*sc,q*sc)});
      const c=ctx();ro.innerHTML='<div class="ro">Quadrats<b>'+c.Q.length+'</b></div>'+names.map(nm=>'<div class="ro">'+nm+' density (est.)<b>'+fmt(c.est(nm))+' per m²</b></div>').join('')+
        (L.simpson?'<div class="ro">Simpson\'s D from your quadrats<b>'+(c.simpson?c.simpson.toFixed(2):'–')+'</b></div>'+(st.reveal?'<div class="ro" style="background:var(--amberbg)">TRUE Simpson\'s D<b>'+c.tsimp.toFixed(2)+'</b></div>':''):'')+(st.reveal?names.map(nm=>'<div class="ro" style="background:var(--amberbg)">'+nm+' TRUE<b>'+fmt(c.truth(nm))+' per m²</b></div>').join(''):'');
      extra.innerHTML=c.Q.length?'<div class="qwrap"><table class="qtab"><tr><th>#</th><th>Method</th><th>x (m)</th>'+names.map(n=>'<th>'+n+'</th>').join('')+'</tr>'+c.Q.map((z,i)=>'<tr><td>'+(i+1)+'</td><td>'+z.how+'</td><td>'+z.x.toFixed(1)+'</td>'+z.c.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</table></div>':'';
      const T=c.Q.filter(z=>z.how==='transect').sort((a,b)=>a.x-b.x);
      if(T.length>=3){extra.insertAdjacentHTML('afterbegin','<h4>Transect: counts along the line</h4><canvas class="labcv" id="lab'+k+'tc"></canvas>');
        const tc=document.getElementById('lab'+k+'tc');const tw=W,th=Math.round(W*0.38);tc.style.height=th+'px';const tg=setupCanvas(tc,tw,th);
        drawChart(tg,tw,th,T.map(z=>z.x),names.map((nm,i)=>({label:nm,color:L.species[i].lineColor||L.species[i].color,data:T.map(z=>z.c[i])})),{xlabel:'distance along transect (m)',ylabel:'count per quadrat'},1)}
      const won=[];tests.forEach((f,j)=>{let ok=false;try{ok=!!f(c)}catch(e){}if(ok){won.push(j);winChal(k,j)}});}
    cv.onclick=e=>{const r=cv.getBoundingClientRect();add((e.clientX-r.left)/sc-q/2,(e.clientY-r.top)/sc-q/2,'chosen');fbk(null,'You chose that spot yourself. That is opportunistic sampling, which risks bias.')};
    addBtn('🎲 Random quadrat',()=>{add(Math.random()*(FW-q),Math.random()*(FH-q),'random')});
    addBtn('🎲 ×10 random',()=>{for(let i=0;i<10;i++)st.Q.push((()=>{const x=Math.random()*(FW-q),y=Math.random()*(FH-q);return{x,y,how:'random',c:count(x,y)}})());save();render()});
    addBtn('📏 Transect (every '+(L.every||4)+' m)',()=>{const y=FH/2-q/2;for(let x=0;x<=FW-q+1e-9;x+=(L.every||4))st.Q.push({x,y,how:'transect',c:count(x,y)});save();render();
      const c=ctx();const T=c.Q.filter(z=>z.how==='transect');fbk(null,'Transect done: look at how the counts change with distance across the field in the table.')});
    addBtn('👁 Reveal the true values',()=>{st.reveal=1;save();render()},true);
    addBtn('Clear quadrats',()=>{st.Q=[];st.reveal=0;save();render()},true);
    size();render();window.addEventListener('resize',()=>{size();render()});
  }
  if(L.mode==='recapture'){
    const pop=orgs.map(o=>({x:o.x,y:o.y,m:0}));const N=pop.length;const tr=L.trap||{x:FW/2,y:FH/2,r:6};const pc=L.pc||0.5;
    st.rc=st.rc||{runs:[]};let phase='start',M=0,C=0,Rr=0,waited=0,caught=[];
    const walk=(steps)=>{const sd=L.speed||0.5;for(let s=0;s<steps;s++)pop.forEach(a=>{a.x+=(Math.random()-.5)*2*sd;a.y+=(Math.random()-.5)*2*sd;if(a.x<0)a.x=-a.x;if(a.y<0)a.y=-a.y;if(a.x>FW)a.x=2*FW-a.x;if(a.y>FH)a.y=2*FH-a.y})};
    const inTrap=a=>(a.x-tr.x)**2+(a.y-tr.y)**2<tr.r*tr.r;
    function render(){bg();g.strokeStyle='#92400e';g.setLineDash([6,4]);g.lineWidth=2;g.beginPath();g.arc(tr.x*sc,tr.y*sc,tr.r*sc,0,6.283);g.stroke();g.setLineDash([]);
      g.fillStyle='#92400e';g.font='12px system-ui';g.fillText('trap area',(tr.x+tr.r*0.72)*sc,(tr.y-tr.r*0.72)*sc);
      pop.forEach(a=>dot(a,a.m?'#ea580c':'#1B1830',a.m?Math.max(2.6,sc*0.14):Math.max(1.8,sc*0.09)));
      ro.innerHTML='<div class="ro">First catch, marked (M)<b>'+(M||'–')+'</b></div><div class="ro">Second catch (C)<b>'+(C||'–')+'</b></div><div class="ro">Marked in second catch (R)<b>'+(phase==='done'?Rr:'–')+'</b></div><div class="ro">Time since release<b>'+(waited?(waited>=48?(waited/24)+' days':waited+' h'):'–')+'</b></div>'+
        (phase==='done'?'<div class="ro" style="background:var(--greenbg)">Estimate N = M×C÷R<b>'+(Rr?Math.round(M*C/Rr):'R = 0, no estimate')+'</b></div>':'')+(st.rc.reveal?'<div class="ro" style="background:var(--amberbg)">TRUE population<b>'+N+'</b></div>':'');
      extra.innerHTML=st.rc.runs.length?'<div class="qwrap"><table class="qtab"><tr><th>Run</th><th>Waited</th><th>M</th><th>C</th><th>R</th><th>Estimate</th></tr>'+st.rc.runs.map((r,i)=>'<tr><td>'+(i+1)+'</td><td>'+r.w+' h</td><td>'+r.M+'</td><td>'+r.C+'</td><td>'+r.R+'</td><td>'+(r.R?Math.round(r.M*r.C/r.R):'–')+'</td></tr>').join('')+'</table></div>':'';}
    const tests=(L.challenges||[]).map(c=>new Function('runs','N','return ('+c.test+')'));
    const check=()=>{tests.forEach((f,j)=>{let ok=false;try{ok=!!f(st.rc.runs.map(r=>Object.assign({est:r.R?r.M*r.C/r.R:0},r)),N)}catch(e){}if(ok)winChal(k,j)})};
    let b1,b2,b3,b4;
    const setBtns=()=>{b1.disabled=phase!=='start';b2.disabled=b3.disabled=!(phase==='released');b4.disabled=!(phase==='released'&&waited>0)};
    b1=addBtn('1. Trap, mark and release',()=>{pop.forEach(a=>a.m=0);M=0;C=0;Rr=0;waited=0;pop.forEach(a=>{if(inTrap(a)&&Math.random()<pc){a.m=1;M++}});phase='released';render();setBtns();
      fbk(null,M+' animals caught in the trap area, marked with a dot of paint and released. Now decide how long to wait.')});
    b2=addBtn('⏱ Wait 1 hour',()=>{walk(L.hourSteps||2);waited+=1;render();setBtns()});
    b3=addBtn('⏱ Wait 2 days',()=>{walk((L.hourSteps||2)*48);waited+=48;render();setBtns()});
    b4=addBtn('2. Trap again and count',()=>{C=0;Rr=0;pop.forEach(a=>{if(inTrap(a)&&Math.random()<pc){C++;if(a.m)Rr++}});phase='done';st.rc.runs.push({w:waited,M,C,R:Rr});save();render();setBtns();check();
      fbk(null,'Second catch: '+C+' animals, '+Rr+' of them marked. Estimate = '+M+' × '+C+' ÷ '+Rr+' = '+(Rr?Math.round(M*C/Rr):'no estimate')+'.');
      setTimeout(()=>{phase='start';setBtns()},50)});
    addBtn('👁 Reveal the true population',()=>{st.rc.reveal=1;save();render()},true);
    size();render();setBtns();window.addEventListener('resize',()=>{size();render()});
  }
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));}
/* decision game: choices change meters; endings depend on the meters */
function buildStoryLab(L,k){const root=document.getElementById('lab'+k);const st=S.lab[k]=S.lab[k]||{};
  root.innerHTML='<h3>'+(L.icon||'🎲')+' '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">Your role</span>'+L.intro+'</div>':'')+
    '<div class="story" id="lab'+k+'st"></div>'+chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  const box=document.getElementById('lab'+k+'st');let v,node,path,step;
  const tests=(L.challenges||[]).map(c=>new Function('v','ending','path','return ('+c.test+')'));
  const meters=()=>'<div class="meters">'+L.vars.map(x=>{const val=v[x.id];const u=(val-x.min)/(x.max-x.min);const good=x.good==='low'?1-u:u;
      return '<div class="meter"><span>'+x.label+'</span><div class="mtr"><i style="width:'+Math.max(0,Math.min(100,u*100))+'%;background:'+(good>0.6?'var(--green)':good>0.35?'var(--amber)':'var(--red)')+'"></i></div><b>'+(x.fmt?x.fmt.replace('{}',(x.max-x.min)<10?val.toFixed(1):Math.round(val)):((x.max-x.min)<10?val.toFixed(1):Math.round(val)))+'</b></div>'}).join('')+'</div>';
  function start(){v={};L.vars.forEach(x=>v[x.id]=x.value);path=[];step=0;show(L.start)}
  function show(id){node=L.nodes[id];step++;
    if(!node||node.ending){end();return}
    box.innerHTML=meters()+'<div class="scene-art">'+(node.art||'')+'</div><div class="sbody"><p class="muted" style="margin:0">Decision '+step+'</p>'+node.text+'</div><div class="schoices">'+node.choices.map((c,i)=>'<button class="choice sch" data-i="'+i+'">'+c.t+'</button>').join('')+'</div>';
    box.querySelectorAll('.sch').forEach(b=>b.onclick=()=>{const c=node.choices[+b.dataset.i];path.push(id+':'+b.dataset.i);
      const before=Object.assign({},v);for(const key in (c.d||{}))v[key]=Math.max(L.vars.find(x=>x.id===key).min,Math.min(L.vars.find(x=>x.id===key).max,v[key]+c.d[key]));
      const ch=L.vars.filter(x=>Math.abs(v[x.id]-before[x.id])>1e-9).map(x=>{const dd=v[x.id]-before[x.id];const good=(x.good==='low')?dd<0:dd>0;return '<span class="chg '+(good?'up':'down')+'">'+x.label+' '+(dd>0?'+':'')+((x.max-x.min)<10?dd.toFixed(1):Math.round(dd))+'</span>'}).join(' ');
      box.innerHTML=meters()+'<div class="scene-art">'+(c.art||node.art||'')+'</div><div class="sbody"><p><b>You chose:</b> '+c.t+'</p><div class="box '+(c.good===false?'warn':'learn')+'"><span class="tag">What happened</span><p>'+c.note+'</p><p>'+ch+'</p></div></div><button class="btn" id="lab'+k+'next">Continue →</button>';
      document.getElementById('lab'+k+'next').onclick=()=>show(c.next)});}
  function end(){const E=L.endings.find(e=>{try{return new Function('v','return ('+e.when+')')(v)}catch(err){return false}})||L.endings[L.endings.length-1];
    st.best=Math.max(st.best||0,E.stars||0);save();
    box.innerHTML=meters()+'<div class="scene-art">'+(E.art||'🏁')+'</div><div class="sbody"><h3 style="margin:.2em 0">'+'⭐'.repeat(E.stars||0)+'☆'.repeat(3-(E.stars||0))+' '+E.title+'</h3><p>'+E.text+'</p></div><button class="btn" id="lab'+k+'again">Play again and try different choices</button>';
    document.getElementById('lab'+k+'again').onclick=start;
    tests.forEach((f,j)=>{let ok=false;try{ok=!!f(v,E.id||E.title,path)}catch(e){}if(ok)winChal(k,j)});}
  start();(L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));}
LABS.forEach((L,k)=>{try{(L.kind==='field'?buildFieldLab:L.kind==='story'?buildStoryLab:L.kind==='code'?buildCodeLab:L.kind==='ipo'?buildIpoLab:L.kind==='cipher'?buildCipherLab:L.kind==='table'?buildTableLab:L.kind==='logic'?buildLogicLab:L.kind==='fp'?buildFpLab:buildModelLab)(L,k)}catch(e){console.error(e);document.getElementById('lab'+k).innerHTML='<p>This lab could not load.</p>'}});

/* ---- abity additions: code labs (CodeBox), the IPO cash machine lab, and the worksheet button ---- */
document.head.insertAdjacentHTML('beforeend','<style>'+
'.vslot{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:28px 18px;border:3px dashed var(--teal2);border-radius:14px;background:var(--tealbg)}.vslot .e{font-size:2.6rem}.vslot b{font-family:Fredoka,Nunito,sans-serif;font-size:1.15rem;color:var(--teal)}.vslot span{color:var(--muted)}'+
'.bins.three{grid-template-columns:1fr 1fr 1fr}@media (max-width:760px){.bins.three{grid-template-columns:1fr}}.bin.c{border-color:#86efac;background:#f0fdf4}'+
'.ctask{border:2px solid var(--line);border-radius:14px;padding:14px 16px;margin:14px 0;background:#fff}.ctask.won{border-color:var(--green);background:var(--greenbg)}.ctask h4{margin:0 0 6px}.ctask .tk{font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--teal2)}'+
'.ipo{display:grid;grid-template-columns:minmax(230px,300px) 1fr;gap:16px;margin-top:10px}@media (max-width:760px){.ipo{grid-template-columns:1fr}}'+
'.atm{background:#1e293b;color:#E3E0F2;border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:10px}.atm .scr{background:#0f766e1a;border:2px solid #334155;border-radius:10px;padding:10px;min-height:70px;font-family:"JetBrains Mono",monospace;font-size:.9rem;color:#a7f3d0;white-space:pre-line}'+
'.atm button{border:0;border-radius:8px;padding:8px 10px;font-weight:800;background:#334155;color:#fff}.atm button.on{background:#16a34a}.atm button:disabled{opacity:.45}.atm .amts{display:grid;grid-template-columns:1fr 1fr;gap:6px}.atm .amts button[aria-pressed=true]{background:#7B5CFF;outline:2px solid #fff}'+
'.atm input{width:100%;padding:8px 10px;border-radius:8px;border:2px solid #334155;background:#1B1830;color:#fff;font-family:"JetBrains Mono",monospace;font-size:1.1rem;letter-spacing:.3em}.atm label{font-size:.8rem;font-weight:700;color:#CFCAEA}.atm .go{background:#7B5CFF;font-size:1rem;padding:10px}'+
'.stages{display:grid;grid-template-columns:1fr;gap:8px}.stg{border:3px solid var(--line);border-radius:12px;padding:10px 12px;background:#fff;transition:.25s}.stg h4{margin:0 0 4px;display:flex;gap:8px;align-items:center}.stg ul{margin:0;padding-left:20px}.stg li{margin:2px 0}.stg.lit{border-color:var(--teal2);box-shadow:0 0 0 4px var(--tealbg)}'+
'.stg.i h4{color:#2563eb}.stg.p h4{color:#7c3aed}.stg.o h4{color:#16a34a}.stg .hw{font-size:.8rem;color:var(--muted);font-weight:700}'+
'.wsbtn{border-radius:999px;padding:4px 12px;font-weight:800;font-size:.85rem;text-decoration:none;white-space:nowrap;font-family:Nunito,sans-serif}.wsbtn.open{background:var(--teal);color:#fff}.wsbtn.shut{background:#E3E0F2;color:#64748b;cursor:not-allowed}'+
'</style>');

function codeTests(t){return (t||[]).map((x,i)=>Array.isArray(x)?{name:'Check '+(i+1),input:x[0],expect:x[1],contains:true,ignoreCase:true}:Object.assign({name:'Check '+(i+1)},x))}
var codeboxP=null;
function loadCodeBox(){if(!codeboxP)codeboxP=new Promise((ok,no)=>{if(window.CodeBox)return ok();const sc=document.createElement('script');sc.src='/codebox.js';sc.onload=ok;sc.onerror=no;document.head.appendChild(sc)});return codeboxP}
function buildCodeLab(L,k){const el=document.getElementById('lab'+k);
  el.innerHTML='<h3>'+L.title+'</h3>'+(L.intro||'')+L.challenges.map((c,j)=>{const id='lab'+k+'c'+j;
    return '<div class="ctask'+(has(id)?' won':'')+'" id="'+id+'li"><span class="tk">Task '+(j+1)+(has(id)?' · done ✓':'')+'</span><h4>'+c.text+'</h4>'+(c.more||'')+
      '<textarea name="'+id+'" data-tests="'+esc(JSON.stringify(codeTests(c.tests)))+'" data-label="Task '+(j+1)+'">'+esc(S.lab[id]!=null?S.lab[id]:(c.starter||''))+'</textarea></div>'}).join('')+
    (L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  loadCodeBox().then(()=>{L.challenges.forEach((c,j)=>{const id='lab'+k+'c'+j;const ta=el.querySelector('textarea[name="'+id+'"]');
    window.CodeBox.build(ta,c.starter||'',{key:'abity-prep-'+D.slug,lang:D.lang||'py'});
    ta.addEventListener('input',()=>{S.lab[id]=ta.value;save()});});
    setInterval(()=>{L.challenges.forEach((c,j)=>{const id='lab'+k+'c'+j;if(has(id))return;const st=window.CodeBox.status(id)||'';const m=st.match(/^(\d+)\/(\d+) checks passed/);
      if(m&&m[1]===m[2]){const box=document.getElementById(id+'li');box.classList.add('won');box.querySelector('.tk').textContent='Task '+(j+1)+' · done ✓';award(id,25);updateChips()}})},1000);
  }).catch(()=>{el.insertAdjacentHTML('beforeend','<p class="feedback bad">The code editor could not load. Check your connection and refresh.</p>')});}

/* IPO lab: a cash machine. The student gives the inputs; the process stage runs its checks one at a time; the output appears. */
function buildIpoLab(L,k){const el=document.getElementById('lab'+k),C=L.atm;
  el.innerHTML='<h3>'+L.title+'</h3>'+(L.intro||'')+
   '<div class="ipo"><div class="atm" aria-label="Cash machine"><div class="scr" id="atm'+k+'scr" aria-live="polite">Insert your card to begin.</div>'+
   '<button type="button" id="atm'+k+'card">💳 Insert card</button>'+
   '<div><label for="atm'+k+'pin">PIN (your card\'s PIN is '+C.pin+')</label><input id="atm'+k+'pin" inputmode="numeric" maxlength="4" autocomplete="off"></div>'+
   '<div><label>Amount</label><div class="amts">'+C.amounts.map(a=>'<button type="button" data-amt="'+a+'" aria-pressed="false">£'+a+'</button>').join('')+'</div></div>'+
   '<button type="button" class="go" id="atm'+k+'go">Enter ⏎</button><button type="button" id="atm'+k+'reset">Start again with a new card</button></div>'+
   '<div class="stages"><div class="stg i" id="atm'+k+'i"><h4>⌨️ Input <span class="hw">card reader, keypad</span></h4><ul><li class="muted">Waiting for data…</li></ul></div>'+
   '<div class="stg p" id="atm'+k+'p"><h4>⚙️ Process <span class="hw">CPU runs the checks</span></h4><ul><li class="muted">Nothing to process yet.</li></ul></div>'+
   '<div class="stg o" id="atm'+k+'o"><h4>💷 Output <span class="hw">screen, cash dispenser, printer</span></h4><ul><li class="muted">No output yet.</li></ul></div></div></div>'+
   chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  const $=s=>document.getElementById('atm'+k+s);let card=false,amt=0,wrong=0,kept=false,balance=C.balance,busy=false;
  const ul=(id,items)=>{$(id).querySelector('ul').innerHTML=items.map(x=>'<li>'+x+'</li>').join('')};
  const lit=id=>['i','p','o'].forEach(x=>$(x).classList.toggle('lit',x===id));
  function reset(){card=false;amt=0;wrong=0;kept=false;balance=C.balance;$('card').classList.remove('on');$('card').disabled=false;$('pin').value='';
    el.querySelectorAll('[data-amt]').forEach(b=>b.setAttribute('aria-pressed','false'));$('scr').textContent='Insert your card to begin.';
    ul('i',['<span class="muted">Waiting for data…</span>']);ul('p',['<span class="muted">Nothing to process yet.</span>']);ul('o',['<span class="muted">No output yet.</span>']);lit('')}
  $('card').onclick=()=>{if(kept)return;card=!card;$('card').classList.toggle('on',card);$('card').textContent=card?'💳 Card inserted':'💳 Insert card';$('scr').textContent=card?'Enter your PIN and choose an amount.':'Insert your card to begin.'};
  el.querySelectorAll('[data-amt]').forEach(b=>b.onclick=()=>{amt=+b.dataset.amt;el.querySelectorAll('[data-amt]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))});
  $('reset').onclick=reset;
  $('go').onclick=()=>{if(busy||kept)return;const pin=$('pin').value.trim();busy=true;
    ul('i',['Card: '+(card?'inserted (account number read)':'<b>none</b>'),'PIN typed: '+(pin?'•'.repeat(pin.length):'<b>none</b>'),'Amount chosen: '+(amt?'£'+amt:'<b>none</b>')]);lit('i');
    const steps=[],out=[];let result='';
    if(!card){steps.push('Is there a card? ✗');out.push('Screen: "Please insert your card"');result='nocard'}
    else if(pin!==C.pin){wrong++;steps.push('Is there a card? ✓','Does the PIN match the one stored for this account? ✗','Count wrong PINs: '+wrong+' of 3');
      if(wrong>=3){kept=true;out.push('Screen: "Card retained. Contact your bank."','The card is not returned');result='kept'}
      else{out.push('Screen: "Incorrect PIN. '+(3-wrong)+' tries left."');result='pin'}}
    else if(!amt){steps.push('Is there a card? ✓','Does the PIN match? ✓','Has an amount been chosen? ✗');out.push('Screen: "Choose an amount"');result='noamt'}
    else if(amt>balance){steps.push('Is there a card? ✓','Does the PIN match? ✓','Is £'+amt+' ≤ balance £'+balance+'? ✗');out.push('Screen: "Insufficient funds"','Card returned');result='funds'}
    else{wrong=0;balance-=amt;steps.push('Is there a card? ✓','Does the PIN match? ✓','Is £'+amt+' ≤ balance £'+(balance+amt)+'? ✓','New balance = £'+(balance+amt)+' − £'+amt+' = £'+balance);out.push('Cash dispensed: £'+amt,'Receipt printed','Card returned');result='cash'}
    ul('p',['<span class="muted">Checking…</span>']);ul('o',['<span class="muted">Waiting for the process stage…</span>']);
    let i=0;setTimeout(function tick(){lit('p');ul('p',steps.slice(0,i+1));i++;if(i<steps.length)return setTimeout(tick,650);
      setTimeout(()=>{lit('o');ul('o',out);$('scr').textContent=out[0].replace(/^Screen: /,'').replace(/"/g,'');busy=false;
        if(result==='kept'){$('card').disabled=true;$('card').classList.remove('on');$('card').textContent='💳 Card kept by the machine'}
        (L.challenges||[]).forEach((c,j)=>{if(c.result===result)winChal(k,j)});updateChips()},650)},650)};}

/* Cipher lab: a Caesar wheel with a crack-every-shift tool, and a Vernam (one-time pad) XOR bench.
   Challenge results: caesar (encrypt c.plain with c.shift), crack (pick the readable shift of c.cipher), vernam (encrypt
   c.plain with a key as long as the message), vdecrypt (get the plaintext back from the ciphertext), short (try a key
   shorter than the message), reuse (encrypt two messages with the same key and compare). */
document.head.insertAdjacentHTML('beforeend','<style>'+
'.cph{border:2px solid var(--line);border-radius:14px;padding:14px 16px;margin:14px 0;background:#fff}.cph h4{margin:0 0 8px}'+
'.cph .row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:8px 0}.cph input[type=text]{flex:1;min-width:160px;padding:8px 10px;border:2px solid var(--line);border-radius:10px;font-family:"JetBrains Mono",monospace;font-size:1rem;text-transform:uppercase}'+
'.cph .out{font-family:"JetBrains Mono",monospace;font-size:1.05rem;background:#1B1830;color:#a7f3d0;border-radius:10px;padding:10px 12px;min-height:44px;word-break:break-all;white-space:pre-wrap}'+
'.abc{display:grid;grid-template-columns:repeat(26,1fr);gap:2px;font-family:"JetBrains Mono",monospace;font-size:.8rem;text-align:center;margin:8px 0;overflow-x:auto}.abc span{padding:3px 0;border-radius:4px;background:#EBE7FD}.abc .c{background:#6A4AF0;color:#fff}'+
'.crk{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:6px;margin-top:8px}.crk button{text-align:left;font-family:"JetBrains Mono",monospace;font-size:.85rem;border:2px solid var(--line);background:#fff;border-radius:8px;padding:6px 8px}.crk button.ok{border-color:var(--green);background:var(--greenbg)}.crk button.no{border-color:#fca5a5;background:#fef2f2}'+
'.xor{width:100%;border-collapse:collapse;font-family:"JetBrains Mono",monospace;font-size:.85rem;margin-top:8px}.xor th,.xor td{border:1px solid var(--line);padding:4px 6px;text-align:center}.xor th{background:#EBE7FD;text-align:left}.xor tr.res td{background:#ecfdf5;font-weight:800}'+
'.xorw{overflow-x:auto}.cph .warn{color:#b91c1c;font-weight:800}'+
'</style>');
function buildCipherLab(L,k){const el=document.getElementById('lab'+k),st=S.lab[k]=S.lab[k]||{};
  const A='ABCDEFGHIJKLMNOPQRSTUVWXYZ',up=t=>String(t||'').toUpperCase();
  const shiftCh=(ch,n)=>{const i=A.indexOf(ch);return i<0?ch:A[((i+n)%26+26)%26]};
  const caesar=(t,n)=>[...up(t)].map(c=>shiftCh(c,n)).join('');
  const bits=n=>n.toString(2).padStart(8,'0');
  const win=(r,test)=>{(L.challenges||[]).forEach((c,j)=>{if(c.result===r&&(!test||test(c)))winChal(k,j)});updateChips()};
  const C=L.crack||{};
  el.innerHTML='<h3>'+L.title+'</h3>'+(L.intro||'')+
   '<div class="cph"><h4>1 · Caesar cipher</h4><div class="row"><label for="cz'+k+'t">Text</label><input type="text" id="cz'+k+'t" maxlength="40" value="'+esc(st.czt||'ATTACK AT DAWN')+'"></div>'+
   '<div class="row"><label for="cz'+k+'s">Shift (the key)</label><input type="range" id="cz'+k+'s" min="0" max="25" value="'+(st.czs||3)+'"><b id="cz'+k+'sv"></b>'+
   '<button type="button" class="btn small" id="cz'+k+'e">Encrypt →</button><button type="button" class="btn small alt" id="cz'+k+'d">← Decrypt</button></div>'+
   '<div class="abc" id="cz'+k+'abc" aria-hidden="true"></div><div class="out" id="cz'+k+'o" aria-live="polite"></div></div>'+
   (C.cipher?'<div class="cph"><h4>2 · Crack it: try every key</h4><p>This was encrypted with a Caesar cipher. There are only 25 useful keys, so a computer can try them all at once. Press the button, then tap the line that makes sense.</p>'+
     '<div class="out">'+esc(C.cipher)+'</div><div class="row"><button type="button" class="btn small" id="cr'+k+'b">Try all 25 shifts</button></div><div class="crk" id="cr'+k+'l"></div><p class="feedback" id="cr'+k+'f"></p></div>':'')+
   '<div class="cph"><h4>'+(C.cipher?'3':'2')+' · Vernam cipher (one-time pad)</h4><p>Each character becomes 8-bit ASCII. Each bit of the message is XORed with the bit of the key underneath it: the same bits give 0, different bits give 1.</p>'+
   '<div class="row"><label for="vn'+k+'p">Message</label><input type="text" id="vn'+k+'p" maxlength="8" value="'+esc(st.vnp||'HI')+'"></div>'+
   '<div class="row"><label for="vn'+k+'k">Key</label><input type="text" id="vn'+k+'k" maxlength="8" value="'+esc(st.vnk||'')+'" placeholder="Type a key or make a random one"><button type="button" class="btn small alt" id="vn'+k+'r">🎲 Random key</button></div>'+
   '<div class="row"><button type="button" class="btn small" id="vn'+k+'e">Encrypt (message XOR key)</button><button type="button" class="btn small alt" id="vn'+k+'d">Decrypt (ciphertext XOR key)</button><button type="button" class="btn small alt" id="vn'+k+'u">Reuse the key on a second message</button></div>'+
   '<div class="xorw" id="vn'+k+'o" aria-live="polite"></div></div>'+
   chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  // Caesar
  const czShow=()=>{const n=+document.getElementById('cz'+k+'s').value;document.getElementById('cz'+k+'sv').textContent=n;
    document.getElementById('cz'+k+'abc').innerHTML=[...A].map(c=>'<span>'+c+'</span>').join('')+[...A].map(c=>'<span class="c">'+shiftCh(c,n)+'</span>').join('')};
  const czT=document.getElementById('cz'+k+'t'),czS=document.getElementById('cz'+k+'s'),czO=document.getElementById('cz'+k+'o');
  czS.oninput=()=>{st.czs=+czS.value;save();czShow()};czT.oninput=()=>{st.czt=czT.value;save()};czShow();
  document.getElementById('cz'+k+'e').onclick=()=>{const n=+czS.value,out=caesar(czT.value,n);czO.textContent='Ciphertext: '+out;win('caesar',c=>up(c.plain)===up(czT.value).trim()&&c.shift===n)};
  document.getElementById('cz'+k+'d').onclick=()=>{const n=+czS.value;czO.textContent='Plaintext: '+caesar(czT.value,-n);win('cdecrypt',c=>up(c.cipher)===up(czT.value).trim()&&c.shift===n)};
  // Crack
  if(C.cipher)document.getElementById('cr'+k+'b').onclick=()=>{const l=document.getElementById('cr'+k+'l');
    l.innerHTML=Array.from({length:25},(_,i)=>i+1).map(n=>'<button type="button" data-n="'+n+'">'+n+': '+esc(caesar(C.cipher,-n))+'</button>').join('');
    l.querySelectorAll('button').forEach(b=>b.onclick=()=>{const n=+b.dataset.n,f=document.getElementById('cr'+k+'f');
      if(n===C.shift){b.className='ok';f.className='feedback ok';f.innerHTML='Cracked: the key was '+n+'. Trying every key like this is a <b>brute-force attack</b>.';win('crack')}
      else{b.className='no';f.className='feedback bad';f.textContent='That one is not English. Keep looking.'}})};
  // Vernam
  const vP=document.getElementById('vn'+k+'p'),vK=document.getElementById('vn'+k+'k'),vO=document.getElementById('vn'+k+'o');
  vP.oninput=()=>{st.vnp=vP.value;save()};vK.oninput=()=>{st.vnk=vK.value;save()};
  document.getElementById('vn'+k+'r').onclick=()=>{const n=Math.max(1,up(vP.value).length);let s='';const r=new Uint8Array(n);crypto.getRandomValues(r);r.forEach(x=>s+=A[x%26]);vK.value=s;st.vnk=s;save()};
  const codes=t=>[...t].map(c=>c.charCodeAt(0)&255);
  const table=(rows)=>'<table class="xor"><tbody>'+rows.map(r=>'<tr'+(r[2]?' class="res"':'')+'><th>'+r[0]+'</th>'+r[1].map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
  let last=null;
  const enc=()=>{const p=up(vP.value).trim(),key=up(vK.value).trim();
    if(!p){vO.innerHTML='<p class="warn">Type a message first.</p>';return null}
    if(!key){vO.innerHTML='<p class="warn">Make a key first.</p>';return null}
    if(key.length<p.length){vO.innerHTML='<p class="warn">The key ('+key.length+' characters) is shorter than the message ('+p.length+'). A Vernam key must be at least as long as the message, or part of the message cannot be encrypted.</p>';win('short');return null}
    const pc=codes(p),kc=codes(key.slice(0,p.length)),cc=pc.map((x,i)=>x^kc[i]);last={p,key:key.slice(0,p.length),cc};return {pc,kc,cc,p,key}};
  document.getElementById('vn'+k+'e').onclick=()=>{const r=enc();if(!r)return;
    vO.innerHTML=table([['Message',[...r.p]],['Message (binary)',r.pc.map(bits)],['Key',[...r.key.slice(0,r.p.length)]],['Key (binary)',r.kc.map(bits)],['Ciphertext (XOR)',r.cc.map(bits),1]])+
      '<p class="muted">Ciphertext in denary: '+r.cc.join(', ')+'. Most of these are not printable characters, so ciphertext is usually shown in binary or hex.</p>';
    win('vernam',c=>!c.plain||up(c.plain)===r.p)};
  document.getElementById('vn'+k+'d').onclick=()=>{if(!last){vO.innerHTML='<p class="warn">Encrypt a message first, then decrypt the ciphertext.</p>';return}
    const kc=codes(last.key),pc=last.cc.map((x,i)=>x^kc[i]);
    vO.innerHTML=table([['Ciphertext',last.cc.map(bits)],['Key (binary)',kc.map(bits)],['Plaintext (XOR)',pc.map(bits),1],['As letters',pc.map(x=>String.fromCharCode(x)),1]])+
      '<p class="muted">XOR with the same key undoes the encryption, so the Vernam cipher is <b>symmetric</b>: one key both encrypts and decrypts.</p>';win('vdecrypt')};
  document.getElementById('vn'+k+'u').onclick=()=>{if(!last){vO.innerHTML='<p class="warn">Encrypt a message first.</p>';return}
    const m2=(L.second||'NO').slice(0,last.p.length).padEnd(last.p.length,'X'),k2=codes(last.key),c2=codes(m2).map((x,i)=>x^k2[i]),both=last.cc.map((x,i)=>x^c2[i]),pp=codes(last.p).map((x,i)=>x^codes(m2)[i]);
    vO.innerHTML=table([['Ciphertext 1',last.cc.map(bits)],['Ciphertext 2 ("'+esc(m2)+'")',c2.map(bits)],['C1 XOR C2',both.map(bits),1],['M1 XOR M2',pp.map(bits),1]])+
      '<p class="warn">The key has vanished: C1 XOR C2 is exactly M1 XOR M2. An attacker who has both ciphertexts can work on the two messages without ever knowing the key. This is why a one-time pad key must be used only once.</p>';win('reuse')};}

/* ---- Year 12 Term 3 labs: a table explorer (keys and functional dependencies), a Boolean expression checker and a
   floating point bench. Challenge results:
   table: key (select exactly c.cols and it is a minimal key), notkey (select c.cols and see a duplicate), dep (select c.from and c.to is shown as determined)
   logic: simplify (an expression equivalent to c.a with at most c.max operators), demorgan (equivalent to c.a with NOT only on single letters),
          differ (load c.a and c.b and tap a row where they differ)
   fp:    make (store c.value; c.norm: it must also be normalised), extreme (c.which: max, mostneg, minpos, leastneg, normalised), closest (closest normalised value to c.value) ---- */
document.head.insertAdjacentHTML('beforeend','<style>'+
'.tlab table{border-collapse:collapse;font-size:.9rem;margin:8px 0;min-width:100%}.tlab th,.tlab td{border:1px solid var(--line);padding:5px 8px;text-align:left;white-space:nowrap}'+
'.tlab th{background:#EBE7FD;cursor:pointer;user-select:none}.tlab th.sel{background:#6A4AF0;color:#fff}.tlab th.dep{background:#dcfce7}.tlab tr.dup td{background:#fee2e2}.tlab td.selc{background:#EBE7FD}'+
'.tlab .tw{overflow-x:auto}.tlab .msg{font-weight:700;margin:6px 0}.tlab .msg.ok{color:#15803d}.tlab .msg.bad{color:#b91c1c}'+
'.blab input{width:100%;padding:8px 10px;border:2px solid var(--line);border-radius:10px;font-family:"JetBrains Mono",monospace;font-size:1rem;margin:4px 0}'+
'.blab .keys{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0}.blab .keys button{font-family:"JetBrains Mono",monospace;border:2px solid var(--line);background:#fff;border-radius:8px;padding:4px 10px;font-weight:700}'+
'.blab table{border-collapse:collapse;font-family:"JetBrains Mono",monospace;font-size:.9rem;margin-top:8px}.blab th,.blab td{border:1px solid var(--line);padding:3px 10px;text-align:center}.blab th{background:#EBE7FD}'+
'.blab tr.diff td{background:#fee2e2;cursor:pointer}.blab tr.diff td.o{font-weight:800;color:#b91c1c}'+
'.fpl .bits{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin:6px 0}.fpl .bits button{width:38px;height:40px;border-radius:8px;border:2px solid #334155;background:#fff;font-family:"JetBrains Mono",monospace;font-size:1.1rem;font-weight:800}'+
'.fpl .bits button.one{background:#6A4AF0;color:#fff}.fpl .bits .pt{font-size:1.6rem;font-weight:900;margin:0 2px}.fpl .bits .lab{min-width:90px;font-weight:800}.fpl .bits small{display:block;font-size:.6rem;font-weight:600}'+
'.fpl .out{font-family:"JetBrains Mono",monospace;background:#1B1830;color:#a7f3d0;border-radius:10px;padding:10px 12px;white-space:pre-wrap;margin-top:8px}'+
'</style>');
function labWin(L,k,r,test){(L.challenges||[]).forEach((c,j)=>{if(c.result===r&&(!test||test(c)))winChal(k,j)});updateChips()}

/* Table explorer. L.table = {cols:[...], rows:[[...]]}. Tap headings to choose attributes. */
function buildTableLab(L,k){const el=document.getElementById('lab'+k),T=L.table,n=T.cols.length;let sel=[];
  el.innerHTML='<h3>'+(L.icon||'🗃️')+' '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">The set-up</span>'+L.intro+'</div>':'')+
   '<div class="tlab"><p>Tap column headings to choose attributes, then use the buttons.</p><div class="tw" id="tl'+k+'t"></div>'+
   '<div class="btnrow"><button class="btn small" id="tl'+k+'k">🔑 Is this a key</button><button class="btn small" id="tl'+k+'d">➡️ What does this determine</button><button class="btn small alt" id="tl'+k+'c">Clear</button></div>'+
   '<p class="msg" id="tl'+k+'m" aria-live="polite"></p></div>'+chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  const key=(r,cs)=>cs.map(c=>String(r[c])).join('\u0001');
  const unique=cs=>{const seen={};for(const r of T.rows){const v=key(r,cs);if(seen[v]!=null)return [seen[v],T.rows.indexOf(r)];seen[v]=T.rows.indexOf(r)}return null};
  const determines=(cs,t)=>{const m={};for(const r of T.rows){const a=key(r,cs),b=String(r[t]);if(m[a]!=null&&m[a]!==b)return false;m[a]=b}return true};
  const same=(a,b)=>a.length===b.length&&a.every(x=>b.includes(x));
  let dups=null,deps=[];
  const draw=()=>{document.getElementById('tl'+k+'t').innerHTML='<table><thead><tr>'+T.cols.map((c,i)=>'<th data-i="'+i+'" class="'+(sel.includes(i)?'sel':deps.includes(i)?'dep':'')+'" tabindex="0" role="button" aria-pressed="'+sel.includes(i)+'">'+esc(c)+'</th>').join('')+'</tr></thead><tbody>'+
    T.rows.map((r,ri)=>'<tr'+(dups&&dups.includes(ri)?' class="dup"':'')+'>'+r.map((v,i)=>'<td'+(sel.includes(i)?' class="selc"':'')+'>'+esc(v)+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
    el.querySelectorAll('#tl'+k+'t th').forEach(th=>{const f=()=>{const i=+th.dataset.i;sel=sel.includes(i)?sel.filter(x=>x!==i):sel.concat(i);dups=null;deps=[];msg('', '');draw()};th.onclick=f;th.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}}})};
  const msg=(t,c)=>{const m=document.getElementById('tl'+k+'m');m.className='msg '+(c||'');m.innerHTML=t};
  const names=cs=>cs.map(i=>T.cols[i]).join(' + ');
  document.getElementById('tl'+k+'c').onclick=()=>{sel=[];dups=null;deps=[];msg('');draw()};
  document.getElementById('tl'+k+'k').onclick=()=>{if(!sel.length)return msg('Choose at least one attribute first.','bad');const d=unique(sel);
    if(d){dups=d;draw();msg(names(sel)+' is not a key: the two red rows have the same value'+(sel.length>1?'s':'')+' for it.','bad');labWin(L,k,'notkey',c=>same(c.cols.map(x=>T.cols.indexOf(x)),sel));return}
    const smaller=sel.filter(i=>!unique(sel.filter(x=>x!==i)));
    if(sel.length>1&&smaller.length<sel.length){const drop=sel.find(i=>!unique(sel.filter(x=>x!==i)));msg(names(sel)+' is unique in this data, but it isn\'t minimal: it still works without '+esc(T.cols[drop])+'. A key has no spare attributes.','bad');return}
    msg(names(sel)+' identifies every row and has no spare attributes, so it works as '+(sel.length>1?'a composite key':'a key')+' for this data.','ok');labWin(L,k,'key',c=>same(c.cols.map(x=>T.cols.indexOf(x)),sel))};
  document.getElementById('tl'+k+'d').onclick=()=>{if(!sel.length)return msg('Choose the attribute(s) on the left of the arrow first.','bad');
    deps=T.cols.map((_,i)=>i).filter(i=>!sel.includes(i)&&determines(sel,i));draw();
    msg(deps.length?names(sel)+' → '+deps.map(i=>esc(T.cols[i])).join(', ')+'. Each value of '+names(sel)+' always comes with the same value of '+(deps.length>1?'each of these':'this')+'.':'In this data, '+names(sel)+' doesn\'t determine any other attribute.',deps.length?'ok':'');
    labWin(L,k,'dep',c=>same(c.from.map(x=>T.cols.indexOf(x)),sel)&&deps.includes(T.cols.indexOf(c.to)))};
  draw()}

/* Boolean expressions: A to D, 0, 1, brackets; AND as . * &; OR as +; XOR as ^ or ⊕; NOT as ¬ ~ ! before, or ' after. */
function boolParse(src){let s=String(src).replace(/\s+/g,'').toUpperCase().replace(/⋅|·|∙|×/g,'.').replace(/⊕/g,'^'),i=0;
  const err=m=>{throw new Error(m)};
  const prim=()=>{const c=s[i];if(!c)err('The expression ends too early.');
    if('¬~!'.includes(c)){i++;return post({t:'not',a:prim()})}
    if(c==='('){i++;const e=or();if(s[i]!==')')err('A bracket isn\'t closed.');i++;return post(e)}
    if(/[A-D]/.test(c)){i++;return post({t:'v',n:c})}
    if(c==='0'||c==='1'){i++;return post({t:'k',v:+c})}
    err('"'+c+'" isn\'t allowed. Use A to D, 0, 1, brackets and the operators shown.')};
  const post=e=>{while(s[i]==="'"){i++;e={t:'not',a:e}}return e};
  const and=()=>{let e=prim();while(i<s.length&&(s[i]==='.'||s[i]==='*'||s[i]==='&'||/[A-D01(¬~!]/.test(s[i]))){if('.*&'.includes(s[i]))i++;e={t:'and',a:e,b:prim()}}return e};
  const xor=()=>{let e=and();while(s[i]==='^'){i++;e={t:'xor',a:e,b:and()}}return e};
  const or=()=>{let e=xor();while(s[i]==='+'){i++;e={t:'or',a:e,b:xor()}}return e};
  if(!s)err('Type an expression.');const e=or();if(i<s.length)err('Something is wrong near "'+s.slice(i)+'".');return e}
function boolEval(e,v){switch(e.t){case'v':return v[e.n];case'k':return e.v;case'not':return 1-boolEval(e.a,v);case'and':return boolEval(e.a,v)&boolEval(e.b,v);case'or':return boolEval(e.a,v)|boolEval(e.b,v);default:return boolEval(e.a,v)^boolEval(e.b,v)}}
function boolOps(e){return e.t==='v'||e.t==='k'?0:e.t==='not'?1+boolOps(e.a):1+boolOps(e.a)+boolOps(e.b)}
function boolVars(e,o){o=o||{};if(e.t==='v')o[e.n]=1;if(e.a)boolVars(e.a,o);if(e.b)boolVars(e.b,o);return o}
function boolNotOnLetters(e){return e.t==='not'?e.a.t==='v':(!e.a||boolNotOnLetters(e.a))&&(!e.b||boolNotOnLetters(e.b))}
function buildLogicLab(L,k){const el=document.getElementById('lab'+k);let cur=null;
  el.innerHTML='<h3>'+(L.icon||'🧮')+' '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">The set-up</span>'+L.intro+'</div>':'')+
   '<div class="blab"><p class="muted">Letters A to D. AND: <code>.</code> &nbsp; OR: <code>+</code> &nbsp; NOT: <code>¬A</code> or <code>A\'</code> &nbsp; XOR: <code>^</code>. Brackets work as usual; AND is done before OR.</p>'+
   (L.load&&L.load.length?'<div class="keys">'+L.load.map((p,j)=>'<button type="button" data-l="'+j+'">'+esc(p.label)+'</button>').join('')+'</div>':'')+
   '<label for="bl'+k+'a"><b>Expression 1</b></label><input id="bl'+k+'a" autocomplete="off" spellcheck="false"><label for="bl'+k+'b"><b>Expression 2</b> (your simplified version)</label><input id="bl'+k+'b" autocomplete="off" spellcheck="false">'+
   '<div class="btnrow"><button class="btn small" id="bl'+k+'go">Compare truth tables</button></div><p class="feedback" id="bl'+k+'f" aria-live="polite"></p><div id="bl'+k+'t" style="overflow-x:auto"></div></div>'+
   chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  const A=document.getElementById('bl'+k+'a'),B=document.getElementById('bl'+k+'b'),F=document.getElementById('bl'+k+'f');
  el.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>{const p=L.load[+b.dataset.l];A.value=p.a;B.value=p.b||'';cur=p;F.textContent='';document.getElementById('bl'+k+'t').innerHTML=''});
  document.getElementById('bl'+k+'go').onclick=()=>{let ea,eb;
    try{ea=boolParse(A.value)}catch(e){F.className='feedback bad';F.textContent='Expression 1: '+e.message;return}
    try{eb=boolParse(B.value)}catch(e){F.className='feedback bad';F.textContent='Expression 2: '+e.message;return}
    const vs=Object.keys(Object.assign(boolVars(ea),boolVars(eb))).sort();if(!vs.length)vs.push('A');
    const rows=[];for(let m=0;m<1<<vs.length;m++){const v={};vs.forEach((x,j)=>v[x]=(m>>(vs.length-1-j))&1);rows.push([v,boolEval(ea,v),boolEval(eb,v)])}
    const diff=rows.filter(r=>r[1]!==r[2]).length;
    document.getElementById('bl'+k+'t').innerHTML='<table><thead><tr>'+vs.map(x=>'<th>'+x+'</th>').join('')+'<th>Expr 1</th><th>Expr 2</th></tr></thead><tbody>'+
      rows.map((r,ri)=>'<tr'+(r[1]!==r[2]?' class="diff" data-r="'+ri+'"':'')+'>'+vs.map(x=>'<td>'+r[0][x]+'</td>').join('')+'<td class="o">'+r[1]+'</td><td class="o">'+r[2]+'</td></tr>').join('')+'</tbody></table>';
    const oa=boolOps(ea),ob=boolOps(eb);
    if(diff){F.className='feedback bad';F.innerHTML='Not equivalent: they differ on '+diff+' row'+(diff>1?'s':'')+' (in red). Tap a red row to see the inputs.'}
    else{F.className='feedback ok';F.innerHTML='Equivalent: the outputs match on every row. Expression 1 uses '+oa+' operator'+(oa===1?'':'s')+', expression 2 uses '+ob+'.'+(boolNotOnLetters(eb)?'':' Expression 2 still has a NOT over more than one letter.')}
    el.querySelectorAll('#bl'+k+'t tr.diff').forEach(tr=>tr.onclick=()=>{const r=rows[+tr.dataset.r];F.innerHTML='With '+vs.map(x=>x+' = '+r[0][x]).join(', ')+': expression 1 gives '+r[1]+' and expression 2 gives '+r[2]+'.';
      (L.challenges||[]).forEach((c,j)=>{if(c.result!=='differ')return;try{if(boolSame(boolParse(c.a),ea)&&boolSame(boolParse(c.b),eb))winChal(k,j)}catch(e){}});updateChips()});
    if(!diff){(L.challenges||[]).forEach((c,j)=>{try{if(!boolSame(boolParse(c.a),ea))return;
      if(c.result==='simplify'&&ob<=c.max)winChal(k,j);if(c.result==='demorgan'&&boolNotOnLetters(eb)&&ob<=(c.max||99))winChal(k,j)}catch(e){}});updateChips()}}}
function boolSame(x,y){const vs=Object.keys(Object.assign(boolVars(x),boolVars(y)));for(let m=0;m<1<<vs.length;m++){const v={};vs.forEach((n,j)=>v[n]=(m>>j)&1);if(boolEval(x,v)!==boolEval(y,v))return false}return true}

/* Floating point bench: L.m mantissa bits, L.e exponent bits, both two's complement, binary point after the mantissa's first bit. */
function fpVal(mb,eb){const m=mb.length,e=eb.length;let mv=-mb[0];for(let i=1;i<m;i++)mv+=mb[i]*Math.pow(2,-i);let ev=-eb[0]*Math.pow(2,e-1);for(let i=1;i<e;i++)ev+=eb[i]*Math.pow(2,e-1-i);return {mv,ev,v:mv*Math.pow(2,ev),norm:mb[0]!==mb[1]}}
function fpAll(m,e){const out=[];for(let a=0;a<1<<m;a++)for(let b=0;b<1<<e;b++){const mb=[...Array(m)].map((_,i)=>(a>>(m-1-i))&1),eb=[...Array(e)].map((_,i)=>(b>>(e-1-i))&1);const r=fpVal(mb,eb);if(r.norm)out.push(r.v)}return out}
function buildFpLab(L,k){const el=document.getElementById('lab'+k),M=L.m||8,E=L.e||4;let mb=Array(M).fill(0),eb=Array(E).fill(0);const ALL=fpAll(M,E);
  const mx=Math.max(...ALL),mn=Math.min(...ALL),mp=Math.min(...ALL.filter(x=>x>0)),ln=Math.max(...ALL.filter(x=>x<0));
  el.innerHTML='<h3>'+(L.icon||'🔢')+' '+L.title+'</h3>'+(L.intro?'<div class="box learn"><span class="tag">The set-up</span>'+L.intro+'</div>':'')+
   '<div class="fpl"><p class="muted">'+M+'-bit mantissa and '+E+'-bit exponent, both two\'s complement. Tap a bit to flip it.</p><div class="bits" id="fp'+k+'m"></div><div class="bits" id="fp'+k+'e"></div>'+
   '<div class="btnrow"><button class="btn small alt" id="fp'+k+'z">All zero</button><button class="btn small alt" id="fp'+k+'n">Normalise it for me</button></div><div class="out" id="fp'+k+'o" aria-live="polite"></div></div>'+
   chalHTML(L,k)+(L.explain||[]).map((x,j)=>askHTML('lab'+k+'e'+j,x.q,x.m)).join('');
  (L.explain||[]).forEach((x,j)=>wireAsk('lab'+k+'e'+j,x.q,x.m,x.scheme));
  const draw=()=>{document.getElementById('fp'+k+'m').innerHTML='<span class="lab">Mantissa</span>'+mb.map((b,i)=>(i===1?'<span class="pt">.</span>':'')+'<button type="button" data-m="'+i+'" class="'+(b?'one':'')+'" aria-label="Mantissa bit '+(i+1)+' is '+b+'">'+b+'<small>'+(i===0?'−1':'2⁻'+'¹²³⁴⁵⁶⁷⁸⁹'[i-1])+'</small></button>').join('');
    document.getElementById('fp'+k+'e').innerHTML='<span class="lab">Exponent</span>'+eb.map((b,i)=>'<button type="button" data-e="'+i+'" class="'+(b?'one':'')+'" aria-label="Exponent bit '+(i+1)+' is '+b+'">'+b+'<small>'+(i===0?'−'+Math.pow(2,E-1):Math.pow(2,E-1-i))+'</small></button>').join('');
    el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{mb[+b.dataset.m]^=1;draw();check()});el.querySelectorAll('[data-e]').forEach(b=>b.onclick=()=>{eb[+b.dataset.e]^=1;draw();check()});
    const r=fpVal(mb,eb);document.getElementById('fp'+k+'o').textContent='Mantissa '+mb[0]+'.'+mb.slice(1).join('')+' = '+r.mv+'\nExponent '+eb.join('')+' = '+r.ev+'\nValue = '+r.mv+' × 2^'+r.ev+' = '+r.v+
      '\n'+(r.norm?'Normalised: the first two mantissa bits are different.':r.mv===0?'Zero: there is no normalised form of zero.':'Not normalised: the first two mantissa bits are the same, so a bit of precision is wasted.')};
  const check=()=>{const r=fpVal(mb,eb),eq=(a,b)=>Math.abs(a-b)<1e-12;
    (L.challenges||[]).forEach((c,j)=>{let ok=false;
      if(c.result==='make')ok=eq(r.v,c.value)&&(!c.norm||r.norm);
      if(c.result==='extreme')ok=r.norm&&eq(r.v,{max:mx,mostneg:mn,minpos:mp,leastneg:ln}[c.which]);
      if(c.result==='closest'){const best=ALL.reduce((a,x)=>Math.abs(x-c.value)<Math.abs(a-c.value)?x:a,ALL[0]);ok=r.norm&&eq(r.v,best)}
      if(ok)winChal(k,j)});updateChips()};
  document.getElementById('fp'+k+'z').onclick=()=>{mb.fill(0);eb.fill(0);draw()};
  document.getElementById('fp'+k+'n').onclick=()=>{let r=fpVal(mb,eb);if(r.mv===0)return;let n=0;while(mb[0]===mb[1]&&n<M){mb=mb.slice(1).concat(0);n++}
    let ev=r.ev-n;const lo=-Math.pow(2,E-1);if(ev<lo){document.getElementById('fp'+k+'o').textContent='The exponent would go below '+lo+', so this number can\'t be normalised in '+E+' bits (underflow).';return}
    eb=[...Array(E)].map((_,i)=>((ev+Math.pow(2,E))>>(E-1-i))&1);draw();document.getElementById('fp'+k+'o').textContent+='\n(Shifted the mantissa '+n+' place'+(n===1?'':'s')+' left and took '+n+' off the exponent.)';check()};
  draw()}

/* Worksheet and Class board buttons: both grey until the teacher opens them for this student's group
   (worksheet: its switch in admin; board: a board session started for the group). A teacher signed in to admin sees a preview. */
function isTeacher(){try{if(sessionStorage.getItem('abity-as-student'))return false;return !!(sessionStorage.getItem('abity-admin')||localStorage.getItem('abity-staff'))}catch(e){return false}}
function gateBtn(id,href,lbl,why){const b=document.getElementById(id);if(!b)return null;
  return{b,shut(t){b.className='wsbtn shut';b.removeAttribute('href');b.title=t||why;b.setAttribute('aria-disabled','true');b.hidden=false},
    open(t){b.className='wsbtn open';b.href=href;b.title=t||lbl;b.removeAttribute('aria-disabled');b.hidden=false}}}
function wsButton(){
  const W=D.ws?gateBtn('wsbtn','/gcse/ws/'+D.slug,'Open the worksheet','Your teacher opens the worksheet in the lesson'):null,
        B=gateBtn('boardbtn','/board','Join the class board','Your teacher opens the class board in the lesson'),all=[W,B].filter(Boolean);
  if(!all.length)return;
  all.forEach(x=>x.shut());
  if(isTeacher()){all.forEach(x=>{x.open('Teacher preview: students see this grey until you open it');const t=x.b.querySelector('span');if(t)t.textContent='Preview: '+t.textContent});return}
  document.addEventListener('click',e=>{const a=e.target.closest('.wsbtn.shut');if(a){e.preventDefault();toast(a.title)}});
  const tok=window.Abity&&Abity.token();if(!tok){all.forEach(x=>x.shut('Open this prep from your class link first'));return}
  const chk=()=>Abity.rpc('site_course',{p_token:tok}).then(c=>{if(!c||!c.ok)return;
    if(W){(c.demo||(c.opened||[]).some(o=>o.kind==='ws'&&o.ref===D.slug))?W.open():W.shut()}
    if(B){(c.demo||c.board)?B.open():B.shut()}}).catch(()=>{});
  chk();setInterval(()=>{if(!document.hidden)chk()},20000);}

updateXP();go(S.mission||1);
wsButton();
/* the sidebar goes in once its styles have arrived; if either fails, the old tabs and buttons stay as they were */
(function(){var c=document.createElement('link');c.rel='stylesheet';c.href='/gcse/rail.css';
  c.onload=function(){var r=document.createElement('script');r.src='/gcse/prep-rail.js';document.body.appendChild(r)};document.head.appendChild(c)})();

/* ---- Prep progress emails: at 10%, 75% and 100% of the XP the teacher gets an email with the student's name, class and
   progress (sent by the prep-done function, once per milestone per device). The name is asked for at the start. ---- */
var PREP_API=(window.GCSE_API||'https://gnxgefgjsgtqgclyvblh.supabase.co/functions/v1/ai-mark').replace(/ai-mark$/,'prep-done');
function me(){return (window.Abity&&Abity.me())||null}
function goodName(n){n=String(n||'').trim();return n.length>=3&&n.indexOf(' ')>0}
S.sent=S.sent||{};
var nameBar=document.createElement('div');nameBar.className='card namebar';nameBar.id='namebar';
document.getElementById('main').before(nameBar);
function drawNameBar(msg){
  if(isTeacher()){document.getElementById('main').hidden=false;nameBar.innerHTML='<b>Teacher preview.</b> You are signed in to admin, so the whole prep and its worksheet are open and no progress emails are sent.';return}
  const m=me();
  if(!m||!m.token){document.getElementById('main').hidden=false;nameBar.innerHTML='<b>Open this prep from your class link</b> so your teacher can see when you have done it.';return}
  const n=m.name||'';
  document.getElementById('main').hidden=!goodName(n);
  nameBar.innerHTML='<form id="nameForm" style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0"><label for="prepName"><b>Your name</b></label>'+
    '<input class="inline-in" id="prepName" maxlength="60" autocomplete="off" placeholder="First name and surname" value="'+esc(n)+'" style="width:240px">'+
    '<button class="btn" type="submit">'+(goodName(n)?'Update':'Start')+'</button><span class="muted" id="nameMsg">'+
    esc(msg||(goodName(n)?'Your teacher is told when you start (10% of the XP), at 75% and at 100%.':'Type your first name and surname before you start.'))+'</span></form>';
  document.getElementById('nameForm').onsubmit=e=>{e.preventDefault();
    const v=Abity.nameCase(document.getElementById('prepName').value);
    if(!goodName(v)){document.getElementById('nameMsg').textContent='Type your first name and surname.';return}
    const mm=me();mm.name=v;Abity.setMe(mm);drawNameBar('Thanks, '+v.split(' ')[0]+'. Your teacher is told when you start (10% of the XP), at 75% and at 100%.');milestone();};
}
var sending=false;
function milestone(){
  if(!nameBar||!PREP_API||isTeacher())return;
  const m=me(),x=xp();if(!m||!m.token||sending)return;
  const level=x>=MAXXP?100:x>=MAXXP*0.75?75:x>=MAXXP*0.1?10:0;
  const todo=[10,75,100].filter(l=>l<=level&&!S.sent[l]);
  if(!todo.length)return;
  if(!goodName(m.name)){drawNameBar('You have reached '+todo[todo.length-1]+'% of the XP. Type your name so your teacher can see.');return}
  const lv=todo[todo.length-1];sending=true;
  const done=[],left=[];MIS.forEach((mi,i)=>{(DONE[i+1]()?done:left).push(mi.title)});
  fetch(PREP_API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:m.token,name:m.name,page:D.slug,title:D.title,level:lv,
    xp:x,max:MAXXP,done,left,quiz:S.quizDone?{score:S.quizBest||0,of:D.quiz.length}:null})})
    .then(r=>r.json().then(j=>{sending=false;
      if(j.ok){todo.forEach(l=>S.sent[l]=true);save();toast(lv===100?'Prep complete: your teacher has been told':lv===75?'75% done: your teacher has been told':'Started: your teacher has been told');milestone();}
      else if(j.signin)drawNameBar();
    })).catch(()=>{sending=false});
}
drawNameBar();milestone();

/* Every prep ends with the way back to the class page */
(function(){const d=document.createElement('p');d.style.cssText='text-align:center;margin:28px 16px';
  d.innerHTML='<a href="/group" style="display:inline-block;color:var(--muted,#64748b);font-weight:700;text-decoration:underline;text-underline-offset:3px;padding:10px 14px">← Back to this week</a>';
  (document.querySelector('main')||document.body).appendChild(d);})();

/* Cognitive load: on a phone the sticky header shrinks once you start reading (css: .top.compact). */
(function(){var h=document.querySelector('.top');if(!h)return;addEventListener('scroll',function(){var y=scrollY,m=h.classList.contains('compact');if(!m&&y>260)h.classList.add('compact');else if(m&&y<40)h.classList.remove('compact')},{passive:true})})();

function makeDemo(){let s=11;const r=()=>(s=s*16807%2147483647)/2147483647,pick=a=>a[Math.floor(r()*a.length)];
 const T=[['Binary and denary',8,['Convert a number to denary','Add two binary numbers','Explain overflow'],'place values','carrying in addition'],
 ['Hexadecimal',0,['Convert hex to binary','Say why hex is used','Convert denary to hex'],'nibble conversion','explaining why hex is used'],
 ['Logic gates',5,['Complete a truth table','Draw the circuit','Write the expression'],'truth tables','combining gates'],
 ['Networks',-17,['Compare LAN and WAN','Explain a star topology','Describe the role of a switch'],'naming hardware','comparing topologies'],
 ['Protocols',-9,['State what HTTPS does','Explain layering','Match protocols to uses'],'matching protocols','explaining layering'],
 ['Cyber threats',3,['Describe phishing','Explain a brute force attack','Suggest two defences'],'describing attacks','linking defences to threats']];
 const data={hand:{},boards:{},alias:{},targets:{},judge:{},atl:{}};
 const names='Ayo Bea Cal Dev Eli Fern Gus Hana Ivo Jay Kit Lena Mo Nia Oz Pia Quin Rae Sam Tess Uma Vic Wren Zed Abe Bo Cy Dot Ed Fay Gil Hal Ida Jed Kai Lou'.split(' ');
 names.forEach((n,i)=>{const group=i<22?'10M':'11A',base=32+r()*52,drift=r()*8-3,style=i%9===4?'rush':i%11===6?'absent':i%7===1?'keen':'';
  T.forEach(([title,hard,qs,strong,weak],w)=>{if(r()<(style==='absent'?.65:style==='keen'?0:.07))return;const target=Math.max(5,Math.min(97,base+hard+drift*w+r()*22-11));
   const questions=qs.concat(qs.map(q=>q+' (apply it)')).map((q,j)=>{const max=j<3?2:4,core=j<3,p=Math.max(0,Math.min(1,target/100+(core?.14:-.14)+r()*.4-.2)),got=Math.round(max*p);
    return{number:j+1,id:'q'+j,section:core?'Core':'Stretch',question:q,max_marks:max,awarded:got,expected:'Demo mark scheme point.',student_answer:got?'Demo answer for '+q.toLowerCase()+'.':(style!=='keen'&&r()<.6?'':'Not sure.'),feedback:got===max?'Clear and accurate.':'Add the missing step and name the key term.',pastes:r()<.012?1:0,seconds_on_question:Math.round(30+r()*200)}});
   const sec=k=>({got:questions.filter(q=>q.section===k).reduce((a,q)=>a+q.awarded,0),of:questions.filter(q=>q.section===k).reduce((a,q)=>a+q.max_marks,0)});
   const core=sec('Core'),st=sec('Stretch'),score=core.got+st.got,pct=Math.round(100*score/18);
   const obj=(t,x)=>({objective:'Students can '+t,marks:x.got,of:x.of,status:x.got/x.of>=.7?'met':x.got/x.of>=.45?'met with help':'not yet met'});
   const day=new Date(Date.UTC(2026,8,8+w*7,16,Math.round(r()*200))).toISOString();
   data.hand[group+n+w]={homework:{code:'D'+w,title,total_marks:18},student:{name:'Demo '+n,group},handed_in_at:day,score,percent:pct,minutes_taken:style==='rush'?Math.round(5+r()*6):style==='keen'?Math.round(34+r()*14):Math.round(14+r()*24),left_page_count:r()<.2?Math.round(r()*8):0,pastes_total:questions.reduce((a,q)=>a+q.pastes,0),accessibility_tools_used:i%13===0,
    needs_moderation:r()<.015,needs_checking:r()<.015,sections:{Core:core,Stretch:st},questions,
    summary:{summary:pct>=60?'A secure piece with room to sharpen explanations.':'Recall is patchy; method needs practice.',strengths:pct>=45?[strong]:[],weaknesses:pct<75?[weak]:[],next_step:'Redo the lowest-scoring question, naming each step.'},
    follow_up:pct<85?{task:'Explain '+weak+' in two sentences.',awarded:r()<.6?2:0,max_marks:2,gap_closed:r()<.6?'yes':'no',student_answer:'Demo follow-up answer.'}:null,
    lesson:{objectives:[obj('recall the key facts of '+title.toLowerCase(),core),obj('apply '+title.toLowerCase()+' to a new problem',st)],asked_teacher:r()<.03?[{q:4,text:'I do not understand what the question wants.'}]:[]}}})});
 ['10M','11A'].forEach(g=>{[2,3].forEach(w=>{const studs=names.filter((_,i)=>(i<22?'10M':'11A')===g).map(n=>{const right=Math.round(r()*6),m=pick(['Mixes up bits and bytes','Thinks a hub and a switch are the same','Confuses LAN with the internet']);
   return{name:'Demo '+n,answered:6,right,percent_correct:Math.round(right/6*100),sure_but_wrong:right<4&&r()<.5?1+Math.round(r()):0,voted_again:Math.round(r()*3),checks:2,checks_right:Math.round(r()*2),misconceptions:right<4&&r()<.7?[{misconception:m,count:1}]:[]}});
  const answers=studs.flatMap(x=>Array.from({length:6},(_,j)=>({student:x.name,slide:j+1,round:1,correct:j<x.right,confidence:pick(['Sure','Think so','Guessing'])})));
  data.boards[g+w]={kind:'board',deck:T[w][0]+' board',class:g,opened_at:new Date(Date.UTC(2026,8,9+w*7,9)).toISOString(),questions:6,students:studs,answers}})});
 return data}

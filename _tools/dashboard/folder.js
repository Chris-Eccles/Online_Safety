/* ---------- linked folder (Chrome and Edge on a computer): read new JSON files from e.g. a OneDrive folder ---------- */
let folder=null;
const canLink=!!window.showDirectoryPicker;
const kv=(mode,fn)=>new Promise(res=>{if(!db)return res(null);const q=fn(db.transaction('s',mode).objectStore('s'));q.onsuccess=()=>res(q.result);q.onerror=()=>res(null)});
async function readDir(dir,n,depth=0){for await(const h of dir.values()){
 if(h.kind==='directory'){if(depth<3)await readDir(h,n,depth+1)}
 else if(/\.json$/i.test(h.name)){try{const j=JSON.parse(await(await h.getFile()).text());
   if(j?.format==='abity-class-file-v1')continue; /* a saved backup must not overwrite newer grades */
   ingestAny(j,n)}catch(_){n.bad++}}}}
async function scanFolder(ask){if(!folder)return;
 try{let ok=await folder.queryPermission({mode:'read'});if(ok!=='granted'&&ask)ok=await folder.requestPermission({mode:'read'});
  if(ok!=='granted'){msg=`Press Read folder to check "${folder.name}" for new files.`;return render()}
  const n={ok:0,dup:0,bad:0};await readDir(folder,n);if(n.ok){demo=null;persist()}
  msg=`"${folder.name}": ${n.ok} new`+(n.bad?`, ${n.bad} not recognised`:'')}
 catch(e){msg='Could not read the folder. Press Link folder and choose it again.'}
 render()}
async function linkFolder(){try{folder=await showDirectoryPicker({id:'abity-results'})}catch(e){return}
 await kv('readwrite',s=>s.put(folder,'folder'));await scanFolder(true)}
async function unlinkFolder(){folder=null;await kv('readwrite',s=>s.delete('folder'));msg='Folder unlinked.';render()}

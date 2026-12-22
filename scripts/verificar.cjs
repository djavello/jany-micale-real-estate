const fs=require('node:fs'), assert=require('node:assert/strict');
const load=name=>JSON.parse(fs.readFileSync(name+'.json','utf8'));
const shots=load('montaje_final'),src=load('manifest'),titles=load('subtitulos');
let pos=0;
assert.equal(src.length,54);
assert.equal(shots.length,35);
assert.deepEqual([...new Set(shots.map(s=>s.scene))],Array.from({length:15},(_,i)=>i+1));
assert.deepEqual(shots.filter(s=>s.voice).map(s=>s.voice),[1,2,3,4,5,6,7]);
assert.equal(new Set(shots.map(s=>s.src)).size,35);
assert.equal(new Set(shots.filter(s=>s.original).map(s=>s.original)).size,34);
const files=['public/tour/final.wav'];
for(const s of shots){
 assert.equal(s.start,pos);
 assert(s.frames>0);
 if(s.original)assert(src.some(v=>v.file===s.original));
 files.push('public/'+s.src);pos+=s.frames;
}
assert.equal(pos,3338);
assert.equal(titles.length,27);
let last=0;
for(const t of titles){
 assert(t.start_ms>=last && t.end_ms>t.start_ms && t.end_ms<=pos*1000/30);
 last=t.end_ms;
}
for(const item of [...src,...load('cortes')])assert(!('id' in item||'url' in item));
if(process.argv.includes('--medios'))for(const file of files)assert(fs.existsSync(file)&&fs.statSync(file).size>0,file);
console.log('OK · 54 originales, 15 escenas, 35 clips, 3338 fotogramas y 27 subtítulos.');

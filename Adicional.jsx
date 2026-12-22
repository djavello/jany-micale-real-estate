import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
import '@fontsource/inter/latin-800-italic.css';

const cues=[
 [6,31,[['y si',[6,10],418,260,108,'serif'],['medio acre',[15,24],530,362,142,'yellow']]],
 [31,82,[['no es',[31,35],387,975,85,'italic'],['suficiente',[41],534,1044,146,'white'],['para ti',[60,69],696,1176,100,'serif']]],
 [87,114,[['el',[87],188,430,94,'serif'],['terreno',[91],324,516,121,'blue'],['de al lado',[100,103,106],386,633,77,'italic']]],
 [114,161,[['también está',[114,125],470,461,91,'serif'],['disponible',[132],534,565,157,'yellow']]]
];
const ease=Easing.bezier(.18,.8,.25,1);
function Shot(){
 const f=useCurrentFrame();
 const [,end,lines]=cues.find(([a,b])=>a<=f&&f<b)||[0,1,[]];
 return <AbsoluteFill>
 <Img src={staticFile('adicional/'+f+'.jpg')} style={{width:1080,height:1920}}/>
 {lines.map(([words,times,x,y,size,style])=>{
 const serif=style==='serif',italic=style==='italic',yellow=style==='yellow';
 const depth=style==='blue'?'0 3px 0 #095987,':yellow?'0 2px 0 #eeb001,0 4px 0 #d39600,0 6px 0 #a56d05,':'0 2px 0 #c7c8cf,';
 const q=Math.min(1,(end-f)/3);
 return <div key={words} style={{position:'absolute',top:y,left:x,whiteSpace:'nowrap',transform:'translate(-50%,'+(-10*(1-q))+'px)',opacity:q,fontFamily:serif?'Bodoni Moda':italic?'Inter':'Montserrat',fontStyle:serif||italic?'italic':'normal',fontSize:size,fontWeight:serif?700:italic?800:900,letterSpacing:'-.055em',lineHeight:1,color:style==='blue'?'#168dc5':yellow?'#ffd000':'white',paintOrder:'stroke fill',WebkitTextStroke:'1.6px #15243d55',textShadow:depth+'0 5px 8px #10203290,0 10px 24px #101b3366'}}>
 {words.split(' ').map((word,i)=>{
 const p=ease(Math.max(0,Math.min(1,(f-times[i]+1)/5)));
 return <span key={word} style={{display:'inline-block',marginLeft:i?'.19em':0,opacity:p,transform:'translateY('+((1-p)*22)+'px) scale('+(1-(1-p)*.09)+')'}}>{word}</span>
 })}
 </div>
 })}
 {f>=132&&<Img src={staticFile('adicional/p'+f+'.png')} style={{position:'absolute',left:330,top:490,width:720,height:335}}/>}
 <Audio src={staticFile('adicional.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Adicional" component={Shot} durationInFrames={161} width={1080} height={1920} fps={30}/>);


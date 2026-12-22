import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
import '@fontsource/inter/latin-800-italic.css';

const cues=[
 [6,23,[['pero en',[6,10],233,394,83,'serif'],['realidad',[13],297,470,109,'serif']]],
 [23,53,[['lo que hace',[23,25,28],470,230,81,'italic'],['especial',[33],555,302,164,'yellow']]],
 [53,77,[['esta',[53],423,1026,92,'italic'],['casa',[59],540,1104,162,'white']]],
 [77,109,[['es su',[77,81],426,392,103,'serif'],['ubicación',[86],531,483,172,'yellow']]]
];
const ease=Easing.bezier(.18,.8,.25,1);
function Shot(){
 const f=useCurrentFrame();
 const [,end,lines]=cues.find(([a,b])=>a<=f&&f<b)||[0,1,[]];
 return <AbsoluteFill>
 <Img src={staticFile('ubicacion/'+f+'.jpg')} style={{width:1080,height:1920}}/>
 {lines.map(([words,times,x,y,size,style])=>{
 const serif=style==='serif',italic=style==='italic',yellow=style==='yellow';
 const depth=yellow?'0 2px 0 #eeb001,0 4px 0 #d39600,0 6px 0 #a56d05,':'0 2px 0 #c7c8cf,';
 const q=Math.min(1,(end-f)/3);
 return <div key={words} style={{position:'absolute',top:y,left:x,whiteSpace:'nowrap',transform:'translate(-50%,'+(-10*(1-q))+'px)',opacity:q,fontFamily:serif?'Bodoni Moda':italic?'Inter':'Montserrat',fontStyle:serif||italic?'italic':'normal',fontSize:size,fontWeight:serif?700:italic?800:900,letterSpacing:'-.055em',lineHeight:1,color:yellow?'#ffd000':'white',paintOrder:'stroke fill',WebkitTextStroke:'1.6px #15243d55',textShadow:depth+'0 5px 8px #10203290,0 10px 24px #101b3366'}}>
 {words.split(' ').map((word,i)=>{
 const p=ease(Math.max(0,Math.min(1,(f-times[i]+1)/5)));
 return <span key={word} style={{display:'inline-block',marginLeft:i?'.19em':0,opacity:p,transform:'translateY('+((1-p)*22)+'px) scale('+(1-(1-p)*.09)+')'}}>{word}</span>
 })}
 </div>
 })}
 {f>=86&&<Img src={staticFile('ubicacion/p'+f+'.png')} style={{position:'absolute',left:180,top:350,width:720,height:370}}/>}
 <Audio src={staticFile('ubicacion.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Ubicacion" component={Shot} durationInFrames={109} width={1080} height={1920} fps={30}/>);

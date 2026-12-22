import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
const ease=t=>Easing.bezier(.17,.8,.28,1)(Math.max(0,Math.min(1,t)));
function Tour(){
 const f=useCurrentFrame();
 const half=ease((f-78)/5);
 function text(word,start,end,x,y,size,color='white',italic=false){
 if(f<start||f>=end)return null;
 const p=ease((f-start+1)/5),q=Math.min(1,(end-f)/3);
 const volume=color==='#ffd000'?'0 2px 0 #e6ad0b,0 5px 0 #cc8b06,0 8px 0 #96600b,':color==='white'?'0 2px 0 #b2bac6,':'0 4px 0 #095987,';
 return <div style={{position:'absolute',left:x,top:y,transform:'translateX(-50%) translateY('+(22*(1-p)-9*(1-q))+'px) scale('+(.89+.11*p)+')',opacity:p*q,whiteSpace:'nowrap',fontFamily:italic?'Bodoni Moda':'Montserrat',fontWeight:italic?700:900,fontStyle:italic?'italic':'normal',fontSize:size,letterSpacing:'-.055em',lineHeight:1,color,WebkitTextStroke:'1.5px #20294055',paintOrder:'stroke fill',textShadow:volume+'0 5px 8px #101e35a0,0 12px 25px #17213566'}}>{word}</div>
 }
 return <AbsoluteFill>
 <Img src={staticFile('habitaciones/'+f+'.jpg')} style={{width:1080,height:1920}}/>
 {text('3',6,40,433+f,155,257,'#ffd000')}
 {text('habitaciones',13,40,513+f*.8,374,113)}
 {f>=13&&f<40&&<Img src={staticFile('habitaciones/p'+f+'.png')} style={{position:'absolute',left:180,top:350,width:720,height:370}}/>}
 {text('un',40,59,210,489,99,'white',true)}
 {text('DEN',44,59,274,580,160,'#168dc5')}
 {text('2',59,101,519-96*half,1098,247,'#ffd000')}
 {text('½',79,101,612,1130,205,'#ffd000')}
 {text('baños',68,101,542,1306,139)}
 <Audio src={staticFile('habitaciones.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Habitaciones" component={Tour} durationInFrames={101} width={1080} height={1920} fps={30}/>);

import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
import '@fontsource/inter/latin-800-italic.css';
const ease=Easing.bezier(.18,.8,.25,1);
function Area(){
 const f=useCurrentFrame();
 const line=(words,times,x,y,size,type)=>{
 const number=type==='number',serif=type==='serif';
 const depth=number?'0 2px 0 #eeb001,0 5px 0 #d39600,0 8px 0 #ba7d05,0 11px 0 #965e09,':'0 2px 0 #c7c8cf,';
 return <div style={{position:'absolute',top:y,left:x,whiteSpace:'nowrap',transform:'translateX(-50%)',fontFamily:serif?'Bodoni Moda':type==='unit'?'Inter':'Montserrat',fontStyle:serif||type==='unit'?'italic':'normal',fontSize:size,fontWeight:serif?700:type==='unit'?800:900,letterSpacing:'-.055em',lineHeight:1,color:number?'#ffd000':'white',paintOrder:'stroke fill',WebkitTextStroke:'1.6px #15243d55',textShadow:depth+'0 6px 9px #10203290,0 13px 26px #101b3366'}}>
 {words.split(' ').map((word,i)=>{
 const p=ease(Math.max(0,Math.min(1,(f-times[i]+1)/(number?6:4))));
 return <span key={word} style={{display:'inline-block',marginLeft:i?'.19em':0,opacity:p,transform:'translateY('+((1-p)*22)+'px) scale('+(1-(1-p)*.105)+')'}}>{word}</span>
 })}
 </div>
 };
 return <AbsoluteFill>
 <Img src={staticFile('superficie/'+f+'.jpg')} style={{width:1080,height:1920}}/>
 {f<22?<AbsoluteFill style={{opacity:Math.min(1,(22-f)/3)}}>
 {line('todo',[6],431,1125,111,'serif')}
 {line('esto',[13],578,1218,151,'bold')}
 </AbsoluteFill>:<AbsoluteFill style={{opacity:Math.min(1,(76-f)/3)}}>
 {line('en más de',[22,25,30],455,205,109,'serif')}
 {line('1,500',[32],548,294,271,'number')}
 {line('sqft',[52],784,533,99,'unit')}
 {f>=32&&<Img src={staticFile('superficie/p'+f+'.png')} style={{position:'absolute',left:100,top:280,width:720,height:440}}/>}
 </AbsoluteFill>}
 <Audio src={staticFile('superficie.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Superficie" component={Area} durationInFrames={76} width={1080} height={1920} fps={30}/>);

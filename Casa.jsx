import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing,interpolate} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/montserrat/latin-800.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
const lines=[
 ['Una casa',[6,12],-115,0,95,700],
 ['completamente',[23],0,95,86,800],
 ['nueva',[44],40,150,174,900],
];
function Kitchen(){
 const f=useCurrentFrame();
 const follow=(out)=>interpolate(f,[0,22,44,65],out);
 return <AbsoluteFill>
 <Img src={staticFile('casa/'+f+'.jpg')} style={{width:1080,height:1920}}/>
 <div style={{position:'absolute',left:follow([388,407,464,497]),top:follow([1286,1312,1336,1374]),transform:'rotate('+follow([-3,-4,-6,-8])+'deg) scale('+follow([.88,.92,.97,1])+')',opacity:Math.min(1,(66-f)/3)}}>
 {lines.map(([words,times,left,top,size,weight],i)=>
 <div key={words} style={{position:'absolute',left,top,whiteSpace:'nowrap',transform:'translateX(-50%)',fontFamily:i?'Montserrat':'Bodoni Moda',fontWeight:weight,fontStyle:i?'normal':'italic',lineHeight:1,fontSize:size,letterSpacing:'-.053em',color:i===2?'#ffd000':'white',WebkitTextStroke:'2px rgba(20,37,53,.47)',paintOrder:'stroke fill',textShadow:(i===2?'0 4px 0 #a26e03,':'')+'0 3px 5px #152238aa,0 8px 19px #0f1e3480'}}>
 {words.split(' ').map((word,k)=>{
 const p=Easing.bezier(.18,.8,.27,1)(Math.max(0,Math.min(1,(f-times[k]+1)/5)));
 return <span key={word} style={{display:'inline-block',marginLeft:k?'.19em':0,opacity:p,transform:'translateY('+(1-p)*24+'px) scale('+(1-.09*(1-p))+')',clipPath:p===1?'none':'inset(-35% -25% '+(95-135*p)+'% -25%)'}}>{word}</span>
 })}
 </div>)}
 </div>
 <Audio src={staticFile('casa.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Casa" component={Kitchen} durationInFrames={66} width={1080} height={1920} fps={30}/>);

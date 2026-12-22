import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,Audio,staticFile,useCurrentFrame,Easing,interpolate} from 'remotion';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/inter/latin-500.css';
import '@fontsource/inter/latin-800-italic.css';
import '@fontsource/bodoni-moda/latin-700-italic.css';
const yellow='#ffd000',white='#fff';
const titles=[
 [5,65,[
 ['Hoy estoy en',[5,10,23],490,242,99,'serif'],
 ['Lehigh Acres',[29,43],540,335,129,'heavy',yellow]]],
 [66,88,[
 ['y le quiero',[66,68,73],454,932,80,'italic'],
 ['mostrar',[79],570,1007,133,'heavy']]],
 [89,119,[
 ['esta',[89],358,414,94,'serif'],
 ['propiedad',[98],536,496,155,'heavy',yellow,true]]],
 [120,140,[
 ['que tiene',[120,124],221,686,63,'italic'],
 ['algo',[131],205,738,115,'heavy']]],
 [141,171,[
 ['que a mí',[141,143,145],653,978,81,'italic'],
 ['realmente',[150],502,1047,126,'serif']]],
 [172,193,[
 ['me',[172],392,276,96,'serif'],
 ['encanta',[178],546,358,154,'heavy',yellow]]],
 [194,239,[
 ['espacio',[194],535,499,177,'heavy',white,true],
 ['y',[211],260,1018,105,'serif'],
 ['privacidad',[218],540,1095,147,'heavy',yellow]]]
];
const anim=Easing.bezier(.18,.8,.27,1);
const clamp=(a)=>Math.min(1,Math.max(0,a));
function Line({row,f,end}){
 const [words,times,x,y,sz,font,color=white]=row;
 const body=font==='heavy',serif=font==='serif';
 const exit=clamp((end-f+1)/3);
 return <div style={{position:'absolute',zIndex:row[7]?1:3,left:x,top:y,transform:'translateX(-50%) translateY('+(-7*(1-exit))+'px)',opacity:exit,whiteSpace:'nowrap',fontFamily:body?'Montserrat':serif?'Bodoni Moda':'Inter',fontWeight:body?900:serif?700:800,fontStyle:body?'normal':'italic',letterSpacing:body?'-.056em':'-.055em',fontSize:sz,lineHeight:1,color,WebkitTextStroke:'1px rgba(35,27,18,.17)',paintOrder:'stroke fill',textShadow:(body?'0 3px 0 '+(color===yellow?'#c5870d':'#c5c9d0')+',':'')+'0 4px 7px #14203288,0 9px 25px #101b3066'}}>
 {words.split(' ').map((w,i)=>{
 const p=anim(clamp((f-times[i]+1)/5));
 return <span key={i} style={{display:'inline-block',marginLeft:i?'.19em':0,opacity:Math.min(1,p*1.45),transform:'translateY('+(1-p)*22+'px) scale('+(1-.085*(1-p))+')',clipPath:p===1?'none':'inset(-35% -25% '+(95-135*p)+'% -25%)'}}>{w}</span>
 })}
 </div>
}
function Shot(){
 const f=useCurrentFrame();
 const [,end,rows]=titles.find(([a,b])=>f>=a&&f<=b)||[0,0,[]];
 const src=staticFile('f/'+f+'.jpg');
 const layers=back=>rows.map((r,i)=>!!r[7]===back&&<Line key={i} f={f} row={r} end={end}/>);
 return <AbsoluteFill>
 <Img src={src} style={{width:1080,height:1920}}/>
 {layers(true)}
 {rows.some(r=>r[7])&&<AbsoluteFill style={{zIndex:2,maskImage:'url("'+staticFile('mask/'+f+'.png')+'")',maskMode:'luminance',maskSize:'100% 100%'}}><Img src={src}/></AbsoluteFill>}
 {layers(false)}
 <div style={{position:'absolute',top:1620,width:'100%',textAlign:'center',fontFamily:'Inter',fontWeight:500,fontSize:36,color:white,textShadow:'0 1px 4px #182238dd,0 2px 12px #0f182eaa',opacity:interpolate(f,[0,7,77,87],[0,1,1,0],{extrapolateRight:'clamp'})}}>6007 Gene Ave N, Lehigh Acres, FL 33971</div>
 <Audio src={staticFile('mix.wav')}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Apertura" component={Shot} durationInFrames={240} width={1080} height={1920} fps={30}/>);



import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,staticFile,useCurrentFrame,Easing,interpolate} from 'remotion';
import '@fontsource/inter/latin-500.css';
import '@fontsource/inter/latin-600.css';
import '@fontsource/montserrat/latin-800.css';
function Card(){
 const f=useCurrentFrame();
 const show=(start,n=16)=>interpolate(f,[start,start+n],[0,1],{easing:Easing.out(Easing.cubic),extrapolateLeft:'clamp',extrapolateRight:'clamp'});
 const line=(text,top,size,delay,heavy=false)=> <div style={{position:'absolute',width:'100%',top,fontFamily:heavy?'Montserrat':'Inter',textAlign:'center',fontSize:size,fontWeight:heavy?800:500,letterSpacing:heavy?'-.035em':'0',lineHeight:1.12,color:'white',textShadow:'0 2px 7px #1a204f65',opacity:show(delay),transform:'translateY('+((1-show(delay))*18)+'px)'}}>{text}</div>;
 return <AbsoluteFill style={{background:'linear-gradient(#58669b,#535989 31%,#312e60 55%,#35375b 82%,#303257)'}}>
 {f<12&&<Img src={staticFile('puente/'+f+'.jpg')} style={{position:'absolute',width:1080,height:1920}}/>}
 <AbsoluteFill style={{background:'linear-gradient(#58669b,#535989 31%,#312e60 55%,#35375b 82%,#303257)',opacity:show(0,12)}}>
 <div style={{position:'absolute',width:956,height:1696,left:62,top:4,maskImage:'linear-gradient(to bottom, transparent,black 5%,black 97%,transparent)'}}>
 <Img src={staticFile('Cierre_Jany.jpg')} style={{width:'100%',height:'100%',maskImage:'linear-gradient(to right,transparent,black 10%,black 90%,transparent)'}}/>
 </div>
 {line('Jany Micale',191,67,5,true)}
 {line('(239) 285-5348',1389,66,11,true)}
 {line('JanyMicaleHomes@gmail.com',1475,42,16)}
 {line('6007 Gene Ave N, Lehigh Acres, FL 33971',1716,35,19)}
 </AbsoluteFill>
 </AbsoluteFill>;
}
registerRoot(()=> <Composition id="Cierre" component={Card} durationInFrames={196} width={1080} height={1920} fps={30}/>);


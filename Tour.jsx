import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Sequence,OffthreadVideo,Audio,staticFile} from 'remotion';
import cuts from './montaje_final.json';
const total=cuts.reduce((n,c)=>n+c.frames,0);
const Film=()=> <AbsoluteFill style={{background:'black'}}>
 {cuts.map(c=><Sequence key={c.src} from={c.start} durationInFrames={c.frames} name={c.scene+' · '+(c.original||'Cierre')}>
 <OffthreadVideo src={staticFile(c.src)} muted style={{width:1080,height:1920}}/>
 </Sequence>)}
 <Audio src={staticFile('tour/final.wav')}/>
 </AbsoluteFill>;
registerRoot(()=> <Composition id="JanyMicale" component={Film} width={1080} height={1920} fps={30} durationInFrames={total}/>);

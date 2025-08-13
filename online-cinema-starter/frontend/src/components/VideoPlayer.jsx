
import React, { useEffect, useRef, useState } from "react";
import Hls from "hls.js";

export default function VideoPlayer({ sources = [], subtitles = [] }){
  const videoRef = useRef();
  const [quality, setQuality] = useState(sources[0]?.quality || "");
  const [lang, setLang] = useState(sources[0]?.lang || "");

  useEffect(()=>{
    play();
  }, [quality, lang]);

  function play(){
    const src = sources.find(s=> (quality ? s.quality===quality : true) && (lang ? s.lang===lang : true)) || sources[0];
    const video = videoRef.current;
    if (!src || !video) return;
    if (Hls.isSupported()) {
      const hls = new Hls();
      hls.loadSource(src.url);
      hls.attachMedia(video);
    } else if (video.canPlayType('application/vnd.apple.mpegurl')) {
      video.src = src.url;
    } else {
      video.src = src.url;
    }
  }

  useEffect(()=>{
    // init once
    play();
  }, []);

  return (
    <div>
      <div style={{display:"flex", gap:8, marginBottom:8}}>
        <select value={quality} onChange={e=>setQuality(e.target.value)}>
          <option value="">Качество (авто)</option>
          {[...new Set(sources.map(s=>s.quality))].map(q=> <option key={q} value={q}>{q}</option>)}
        </select>
        <select value={lang} onChange={e=>setLang(e.target.value)}>
          <option value="">Язык (любой)</option>
          {[...new Set(sources.map(s=>s.lang))].map(l=> <option key={l} value={l}>{l}</option>)}
        </select>
      </div>
      <video ref={videoRef} controls style={{width:"100%", maxWidth:900, background:"#000"}}>
        {subtitles.map((t,i)=> (
          <track key={i} kind="subtitles" srcLang={t.lang} label={t.label} src={t.url} default={i===0} />
        ))}
      </video>
    </div>
  );
}

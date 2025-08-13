
import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { api } from "../api";
import VideoPlayer from "../components/VideoPlayer";

export default function Movie(){
  const { id } = useParams();
  const [item, setItem] = useState(null);
  const [score, setScore] = useState(0);

  useEffect(()=>{
    api("/content/"+id).then(setItem);
  }, [id]);

  if(!item) return <div style={{padding:16}}>Загрузка...</div>;

  async function rate(){
    await api(`/content/${id}/rate`, {method:"POST", body: JSON.stringify({score})});
    const updated = await api("/content/"+id); setItem(updated);
  }
  async function toggleLike(){
    await api(`/content/${id}/like`, {method:"POST"});
  }

  return (
    <div style={{minHeight:"100vh",
      backgroundImage:`url(${item.backdrop_url})`,
      backgroundSize:"cover", backgroundPosition:"center"}}>
      <div style={{backdropFilter:"blur(4px)", background:"rgba(0,0,0,0.5)", color:"#fff", padding:16}}>
        <h1>{item.title}</h1>
        <div style={{opacity:.9}}>{item.year} · {item.country} · {item.genres}</div>
        <p style={{maxWidth:800}}>{item.description}</p>
        <div style={{display:"flex", gap:8, marginBottom:12}}>
          <a href={item.trailer_url} target="_blank">Трейлер</a>
          <button onClick={toggleLike}>❤ В понравившееся</button>
        </div>
        <VideoPlayer sources={item.sources} subtitles={item.subtitle_tracks}/>
        <div style={{marginTop:12}}>
          <span>Поставьте оценку: </span>
          <input type="number" min="0" max="10" step="0.5" value={score} onChange={e=>setScore(e.target.value)}/> 
          <button onClick={rate}>Оценить</button>
          <span style={{marginLeft:12}}>Текущий рейтинг: {item.rating}</span>
        </div>
      </div>
    </div>
  );
}

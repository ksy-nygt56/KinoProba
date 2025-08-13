
import React, { useEffect, useState } from "react";
import { api } from "../api";
import { Link } from "react-router-dom";

export default function Home(){
  const [catalog, setCatalog] = useState([]);
  const [q, setQ] = useState("");
  const [filters, setFilters] = useState({type:"", genre:"", country:"", year:"", min_rating:""});

  async function load(){
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k,v])=>{ if(v) params.append(k, v) });
    if(q) params.append("q", q);
    const data = await api("/content/catalog?"+params.toString());
    setCatalog(data);
  }
  useEffect(()=>{ load(); }, []);

  return (
    <div style={{padding:16}}>
      <h2>Главная</h2>
      <div style={{display:"flex", gap:8, marginBottom:12}}>
        <input placeholder="Поиск" value={q} onChange={e=>setQ(e.target.value)} />
        <select value={filters.type} onChange={e=>setFilters({...filters, type:e.target.value})}>
          <option value="">Тип</option>
          <option value="movie">Фильмы</option>
          <option value="series">Сериалы</option>
        </select>
        <input placeholder="Жанр" value={filters.genre} onChange={e=>setFilters({...filters, genre:e.target.value})} />
        <input placeholder="Страна" value={filters.country} onChange={e=>setFilters({...filters, country:e.target.value})} />
        <input placeholder="Год" value={filters.year} onChange={e=>setFilters({...filters, year:e.target.value})} />
        <input placeholder="Рейтинг от" value={filters.min_rating} onChange={e=>setFilters({...filters, min_rating:e.target.value})} />
        <button onClick={load}>Найти</button>
      </div>
      <div style={{display:"grid", gridTemplateColumns:"repeat(auto-fill, 160px)", gap:12}}>
        {catalog.map(c=> (
          <Link key={c.id} to={`/movie/${c.id}`} style={{textDecoration:"none", color:"inherit"}}>
            <div>
              <img src={c.poster_url} alt={c.title} style={{width:"160px", height:"240px", objectFit:"cover", borderRadius:8}}/>
              <div style={{marginTop:6}}>
                <b>{c.title}</b><div style={{opacity:.7}}>{c.year} · ⭐ {c.rating}</div>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}

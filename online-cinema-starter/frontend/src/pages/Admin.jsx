
import React, { useState } from "react";
import { api } from "../api";

export default function Admin(){
  const [form, setForm] = useState({
    type:"movie", title:"", description:"", year:2024, country:"", genres:"",
    poster_url:"", backdrop_url:"", trailer_url:"", sources:"", subtitles:""
  });

  async function submit(e){
    e.preventDefault();
    const payload = {
      ...form,
      genres: form.genres.split(",").map(s=>s.trim()),
      sources: form.sources? JSON.parse(form.sources) : [],
      subtitle_tracks: form.subtitles? JSON.parse(form.subtitles) : [],
    };
    const res = await api("/content", {method:"POST", body: JSON.stringify(payload)});
    alert("Создан контент id="+res.id);
  }

  return (
    <form onSubmit={submit} style={{padding:16, display:"grid", gap:8, maxWidth:720}}>
      <h2>Админка: Добавить контент</h2>
      <select value={form.type} onChange={e=>setForm({...form, type:e.target.value})}>
        <option value="movie">Фильм</option>
        <option value="series">Сериал</option>
      </select>
      <input placeholder="Название" value={form.title} onChange={e=>setForm({...form, title:e.target.value})}/>
      <textarea placeholder="Описание" value={form.description} onChange={e=>setForm({...form, description:e.target.value})}/>
      <input placeholder="Год" value={form.year} onChange={e=>setForm({...form, year:e.target.value})}/>
      <input placeholder="Страна" value={form.country} onChange={e=>setForm({...form, country:e.target.value})}/>
      <input placeholder="Жанры (через ,)" value={form.genres} onChange={e=>setForm({...form, genres:e.target.value})}/>
      <input placeholder="Poster URL" value={form.poster_url} onChange={e=>setForm({...form, poster_url:e.target.value})}/>
      <input placeholder="Backdrop URL" value={form.backdrop_url} onChange={e=>setForm({...form, backdrop_url:e.target.value})}/>
      <input placeholder="Trailer URL" value={form.trailer_url} onChange={e=>setForm({...form, trailer_url:e.target.value})}/>
      <textarea placeholder='Источники (JSON [{"quality":"1080p","lang":"ru","url":"..."}])'
        value={form.sources} onChange={e=>setForm({...form, sources:e.target.value})}/>
      <textarea placeholder='Субтитры (JSON [{"lang":"ru","label":"Русские","url":"..."}])'
        value={form.subtitles} onChange={e=>setForm({...form, subtitles:e.target.value})}/>
      <button type="submit">Сохранить</button>
    </form>
  );
}


import React, { useState } from "react";
import { api } from "../api";

export default function Register(){
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [language, setLanguage] = useState("ru");

  async function submit(e){
    e.preventDefault();
    await api("/auth/register", {method:"POST", body: JSON.stringify({email, password, language})});
    location.href="/login";
  }

  return (
    <form onSubmit={submit} style={{padding:16, display:"grid", gap:8, maxWidth:360}}>
      <h2>Регистрация</h2>
      <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input placeholder="Пароль" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <select value={language} onChange={e=>setLanguage(e.target.value)}>
        <option value="ru">Русский</option>
        <option value="en">English</option>
      </select>
      <button type="submit">Создать аккаунт</button>
    </form>
  );
}

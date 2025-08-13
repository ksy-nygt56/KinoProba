
import React, { useState } from "react";
import { api } from "../api";

export default function Login(){
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  async function submit(e){
    e.preventDefault();
    const data = await api("/auth/login", {method:"POST", body: JSON.stringify({email, password})});
    localStorage.setItem("token", data.access_token);
    location.href="/";
  }

  return (
    <form onSubmit={submit} style={{padding:16, display:"grid", gap:8, maxWidth:360}}>
      <h2>Вход</h2>
      <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input placeholder="Пароль" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <button type="submit">Войти</button>
    </form>
  );
}

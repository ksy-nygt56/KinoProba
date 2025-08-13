
import React from "react";
import { Link } from "react-router-dom";

export default function Header(){
  const token = localStorage.getItem("token");
  return (
    <nav style={{display:"flex", gap:12, padding:12, borderBottom:"1px solid #ddd"}}>
      <Link to="/">Главная</Link>
      <Link to="/settings">Настройки</Link>
      <Link to="/admin">Админ</Link>
      {token ? <a href="#" onClick={()=>{localStorage.removeItem("token"); location.href="/"}}>Выйти</a> : <>
        <Link to="/login">Вход</Link>
        <Link to="/register">Регистрация</Link>
      </>}
    </nav>
  );
}

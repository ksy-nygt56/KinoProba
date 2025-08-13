
import React, { useEffect, useState } from "react";
import { api } from "../api";

export default function Settings(){
  const [me, setMe] = useState(null);
  const [deviceName, setDeviceName] = useState("Мой девайс");

  useEffect(()=>{
    const token = localStorage.getItem("token");
    if (token) api("/auth/me").then(setMe).catch(()=>setMe(null));
  }, []);

  async function registerDevice(){
    await api("/auth/devices/register", {method:"POST", body: JSON.stringify({name: deviceName})});
    alert("Устройство добавлено!");
  }

  return (
    <div style={{padding:16}}>
      <h2>Настройки</h2>
      <div>
        <div>Подписка: {me?.subscription_tier || "free"}</div>
        <button onClick={registerDevice}>Добавить устройство</button>
      </div>
    </div>
  );
}

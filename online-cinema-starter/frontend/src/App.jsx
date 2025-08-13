
import React, { useEffect, useState } from "react";
import { Outlet, Link, useNavigate } from "react-router-dom";
import Header from "./components/Header";

export default function App(){
  return (
    <div>
      <Header/>
      <Outlet/>
    </div>
  );
}

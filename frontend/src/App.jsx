import React, { useState } from 'react';
import Login from './pages/login';
import Register from './pages/register';
import Dashboard from './pages/Dashboard';

export default function App() {
  const [page, setPage] = useState(localStorage.getItem("token") ? "dashboard" : "login");

  return (
    <div>
      {page === "login" && (
        <Login
          onLogin={() => setPage("dashboard")}
          onSwitch={() => setPage("register")}
        />
      )}

      {page === "register" && (
        <Register
          onSwitch={() => setPage("login")}
          onRegister={() => setPage("dashboard")}
        />
      )}

      {page === "dashboard" && <Dashboard onLogout={() => setPage("login")} />}
    </div>
  );
}

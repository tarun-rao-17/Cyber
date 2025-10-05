import { useState } from "react";
import API from "../services/api";

export default function Register({ onSwitch, onRegister }) {
  const [form, setForm] = useState({ username: "", password: "" });
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await API.post("/auth/register", form);
      setMessage(res.data.message || "Registered successfully");

      // 👇 Auto login (if backend returns token)
      if (res.data.token) {
        localStorage.setItem("token", res.data.token);
        onRegister();
      } else {
        // If backend doesn't return token, redirect to login instead
        onSwitch();
      }
    } catch (err) {
      if (err.response && err.response.data) {
        setMessage(
          err.response.data.error ||
            err.response.data.message ||
            "Something went wrong"
        );
      } else {
        setMessage("Server error");
      }
    }
  };

  return (
    <div className="auth-container">
      <h2>Register</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Username"
          value={form.username}
          onChange={(e) => setForm({ ...form, username: e.target.value })}
        />
        <input
          type="password"
          placeholder="Password"
          value={form.password}
          onChange={(e) => setForm({ ...form, password: e.target.value })}
        />
        <button type="submit">Register</button>
      </form>
      <p>{message}</p>
      <p>
        Already have an account? <button onClick={onSwitch}>Login</button>
      </p>
    </div>
  );
}

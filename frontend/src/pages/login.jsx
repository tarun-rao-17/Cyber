import { useState } from "react";
import API from "../services/api";

export default function Login({onLogin,onSwitch}) {

    const[form,setForm]=useState({username:"",password:""})
    const[message,setMessage]=useState("")

    const handleSubmit=async(e)=>{
        e.preventDefault()
        try{
          const res=await API.post('/auth/login',form)
          localStorage.setItem("token",res.data.token)

            onLogin()

        }
        catch(err){
          setMessage(err.response?.data?.error || "Login failed");
        }
    }

    return (
    <div className="auth-container">
      <h2>Login</h2>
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
        <button type="submit">Login</button>
      </form>
      <p>{message}</p>
      <p>
        Don’t have an account? <button onClick={onSwitch}>Register</button>
      </p>
    </div>
  );


}

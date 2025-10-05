import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:5000",
});

// ✅ Add this interceptor so all requests have correct headers
API.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = token;
  }
  if (!(config.data instanceof FormData)) {
    config.headers["Content-Type"] = "application/json";
  }
  return config;
});

export default API;

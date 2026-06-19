import axios from "axios";
import { useAppStore } from "../store/useAppStore";

export const api = axios.create({
  baseURL: "/api"
});

api.interceptors.request.use((config) => {
  const accessToken = useAppStore.getState().accessToken;
  if (accessToken) {
    config.headers.Authorization = `Bearer ${accessToken}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      useAppStore.getState().logout();
    }
    return Promise.reject(error);
  }
);

export async function ensureDemoUser() {
  // Removed auto-demo user - users must register/login now
}

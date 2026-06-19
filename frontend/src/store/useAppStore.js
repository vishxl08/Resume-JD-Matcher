import { create } from "zustand";
import { persist } from "zustand/middleware";

export const useAppStore = create(persist(
  (set) => ({
    latestAnalysis: null,
    setLatestAnalysis: (analysis) => set({ latestAnalysis: analysis }),
    darkMode: false,
    toggleDarkMode: () => set((state) => ({ darkMode: !state.darkMode })),
    user: null,
    accessToken: null,
    refreshToken: null,
    setAuth: (user, access, refresh) => set({ user, accessToken: access, refreshToken: refresh }),
    logout: () => set({ user: null, accessToken: null, refreshToken: null }),
  }),
  { name: "app-storage" }
));

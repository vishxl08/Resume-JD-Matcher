import { BarChart3, FileText, History, Home, Library, Moon, PlusCircle, Sun, LogOut } from "lucide-react";
import { NavLink, Route, Routes, Navigate } from "react-router-dom";

import Dashboard from "./pages/Dashboard.jsx";
import HistoryPage from "./pages/HistoryPage.jsx";
import Landing from "./pages/Landing.jsx";
import NewAnalysis from "./pages/NewAnalysis.jsx";
import Results from "./pages/Results.jsx";
import Resumes from "./pages/Resumes.jsx";
import Login from "./pages/Login.jsx";
import Register from "./pages/Register.jsx";
import { useAppStore } from "./store/useAppStore.js";

const nav = [
  { to: "/", label: "Landing", icon: Home },
  { to: "/dashboard", label: "Dashboard", icon: BarChart3, protected: true },
  { to: "/analyse/new", label: "New Analysis", icon: PlusCircle, protected: true },
  { to: "/history", label: "History", icon: History, protected: true },
  { to: "/resumes", label: "Resumes", icon: Library, protected: true }
];

function ProtectedRoute({ children }) {
  const isAuthenticated = useAppStore((state) => !!state.accessToken);
  return isAuthenticated ? children : <Navigate to="/login" replace />;
}

export default function App() {
  const darkMode = useAppStore((state) => state.darkMode);
  const toggleDarkMode = useAppStore((state) => state.toggleDarkMode);
  const isAuthenticated = useAppStore((state) => !!state.accessToken);
  const user = useAppStore((state) => state.user);
  const logout = useAppStore((state) => state.logout);

  return (
    <div className={`app-shell ${darkMode ? "dark" : ""}`}>
      <aside className="sidebar">
        <div className="brand">
          <div className="logo"><FileText size={22} /></div>
          <div>
            <strong>Resume JD Matcher</strong>
            <span>Django + React portfolio app</span>
          </div>
        </div>
        <nav>
          {nav.map(({ to, label, icon: Icon, protected: isProtected }) => {
            if (isProtected && !isAuthenticated) return null;
            return (
              <NavLink key={to} to={to} end={to === "/"}>
                <Icon size={18} />
                {label}
              </NavLink>
            );
          })}
          <button onClick={toggleDarkMode} className="dark-toggle">
            {darkMode ? <Sun size={18} /> : <Moon size={18} />}
            {darkMode ? "Light Mode" : "Dark Mode"}
          </button>
          {isAuthenticated && (
            <button onClick={logout} className="dark-toggle">
              <LogOut size={18} />
              Logout {user?.username}
            </button>
          )}
          {!isAuthenticated && (
            <>
              <NavLink to="/login">
                <FileText size={18} />
                Login
              </NavLink>
              <NavLink to="/register">
                <FileText size={18} />
                Register
              </NavLink>
            </>
          )}
        </nav>
      </aside>
      <main>
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/dashboard" element={
            <ProtectedRoute><Dashboard /></ProtectedRoute>
          } />
          <Route path="/analyse/new" element={
            <ProtectedRoute><NewAnalysis /></ProtectedRoute>
          } />
          <Route path="/analyse/:id" element={
            <ProtectedRoute><Results /></ProtectedRoute>
          } />
          <Route path="/history" element={
            <ProtectedRoute><HistoryPage /></ProtectedRoute>
          } />
          <Route path="/resumes" element={
            <ProtectedRoute><Resumes /></ProtectedRoute>
          } />
        </Routes>
      </main>
    </div>
  );
}

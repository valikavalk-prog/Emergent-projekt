import { Link, NavLink, useNavigate } from "react-router-dom";
import { useState } from "react";
import { useAuth } from "@/contexts/AuthContext";
import { List, X, User, SignOut, Crown } from "@phosphor-icons/react";

const navItems = [
  { to: "/kaszinok", label: "Kaszinók" },
  { to: "/bonuszok", label: "Bónuszok" },
  { to: "/sportfogadas", label: "Sportfogadás" },
  { to: "/strategiak", label: "Stratégiák" },
  { to: "/kalkulatorok", label: "Kalkulátorok" },
  { to: "/tippek", label: "Napi Tippek" },
  { to: "/utmutatok", label: "Útmutatók" },
];

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  return (
    <header className="sticky top-0 z-50 glass-strong border-b border-white/10" data-testid="navbar">
      <div className="container-app flex items-center justify-between h-16 md:h-20">
        <Link to="/" className="flex items-center gap-2 group" data-testid="navbar-logo">
          <Crown weight="duotone" className="w-7 h-7 text-gold" />
          <span className="font-display text-2xl md:text-3xl gold-text tracking-tight">BonuszVadász</span>
        </Link>

        <nav className="hidden lg:flex items-center gap-1">
          {navItems.map((n) => (
            <NavLink
              key={n.to}
              to={n.to}
              data-testid={`nav-${n.to.slice(1)}`}
              className={({ isActive }) =>
                `px-3 py-2 text-sm font-medium transition-colors ${isActive ? "text-gold" : "text-zinc-300 hover:text-gold"}`
              }
            >
              {n.label}
            </NavLink>
          ))}
        </nav>

        <div className="hidden lg:flex items-center gap-3">
          {user ? (
            <>
              {user.role === "admin" && (
                <Link to="/admin" className="btn-ghost text-sm" data-testid="navbar-admin">Admin</Link>
              )}
              <Link to="/profil" className="flex items-center gap-2 text-sm text-zinc-300 hover:text-gold" data-testid="navbar-profile">
                <User weight="duotone" className="w-5 h-5" /> {user.name}
              </Link>
              <button onClick={() => { logout(); navigate("/"); }} className="btn-ghost text-sm" data-testid="navbar-logout">
                <SignOut weight="duotone" className="w-4 h-4 inline mr-1" /> Kijelentkezés
              </button>
            </>
          ) : (
            <>
              <Link to="/belepes" className="btn-ghost text-sm" data-testid="navbar-login">Belépés</Link>
              <Link to="/regisztracio" className="btn-gold text-sm" data-testid="navbar-register">Regisztráció</Link>
            </>
          )}
        </div>

        <button
          className="lg:hidden p-2 text-gold"
          onClick={() => setOpen(!open)}
          data-testid="navbar-mobile-toggle"
          aria-label="Menü"
        >
          {open ? <X weight="bold" className="w-6 h-6" /> : <List weight="bold" className="w-6 h-6" />}
        </button>
      </div>

      {open && (
        <div className="lg:hidden glass-strong border-t border-white/10 py-4" data-testid="navbar-mobile-menu">
          <div className="container-app flex flex-col gap-1">
            {navItems.map((n) => (
              <Link
                key={n.to}
                to={n.to}
                onClick={() => setOpen(false)}
                className="py-3 px-2 text-zinc-300 hover:text-gold border-b border-white/5"
                data-testid={`mobile-nav-${n.to.slice(1)}`}
              >
                {n.label}
              </Link>
            ))}
            <div className="flex gap-2 pt-3">
              {user ? (
                <>
                  <Link to="/profil" onClick={() => setOpen(false)} className="btn-ghost flex-1 text-center text-sm">Profil</Link>
                  <button onClick={() => { logout(); setOpen(false); navigate("/"); }} className="btn-ghost flex-1 text-sm">Kijelentkezés</button>
                </>
              ) : (
                <>
                  <Link to="/belepes" onClick={() => setOpen(false)} className="btn-ghost flex-1 text-center text-sm">Belépés</Link>
                  <Link to="/regisztracio" onClick={() => setOpen(false)} className="btn-gold flex-1 text-center text-sm">Regisztráció</Link>
                </>
              )}
            </div>
          </div>
        </div>
      )}
    </header>
  );
}

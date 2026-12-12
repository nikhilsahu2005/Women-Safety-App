import React, { useContext } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { Shield, LogOut, User as UserIcon } from 'lucide-react';
import { AuthContext } from '../context/AuthContext.jsx';

const Navbar = () => {
  const { user, logout } = useContext(AuthContext);
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="sticky top-0 z-40 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3">
        <Link to="/" className="flex items-center gap-2 font-bold text-navy-900">
          <Shield className="text-danger" />
          <span className="hidden sm:inline">Women Safety SOS</span>
        </Link>
        {user ? (
          <div className="flex items-center gap-2">
            <Link to="/dashboard" className={`rounded-lg px-3 py-2 text-sm font-medium ${isActive('/dashboard') ? 'bg-navy-900 text-white' : 'text-slate-700 hover:bg-slate-100'}`}>Dashboard</Link>
            <Link to="/contacts" className={`rounded-lg px-3 py-2 text-sm font-medium ${isActive('/contacts') ? 'bg-navy-900 text-white' : 'text-slate-700 hover:bg-slate-100'}`}>Contacts</Link>
            <Link to="/history" className={`rounded-lg px-3 py-2 text-sm font-medium ${isActive('/history') ? 'bg-navy-900 text-white' : 'text-slate-700 hover:bg-slate-100'}`}>History</Link>
            <Link to="/profile" className={`rounded-lg px-3 py-2 text-sm font-medium ${isActive('/profile') ? 'bg-navy-900 text-white' : 'text-slate-700 hover:bg-slate-100'}`}>
              <UserIcon size={16} className="inline" />
            </Link>
            <button onClick={handleLogout} className="rounded-lg px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100">
              <LogOut size={16} className="inline" />
            </button>
          </div>
        ) : (
          <div className="flex items-center gap-2">
            <Link to="/login" className="rounded-lg px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100">Login</Link>
            <Link to="/register" className="btn-primary text-sm">Register</Link>
          </div>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
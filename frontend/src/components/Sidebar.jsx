import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, Users, History, User, ShieldAlert } from 'lucide-react';

const items = [
  { to: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/contacts', label: 'Emergency Contacts', icon: Users },
  { to: '/history', label: 'SOS History', icon: History },
  { to: '/profile', label: 'Profile', icon: User },
];

const Sidebar = () => {
  const location = useLocation();
  return (
    <aside className="hidden w-60 shrink-0 border-r border-slate-200 bg-white p-4 md:block">
      <div className="mb-6 flex items-center gap-2 text-navy-900">
        <ShieldAlert className="text-danger" />
        <span className="font-semibold">Safety Panel</span>
      </div>
      <nav className="space-y-1">
        {items.map((it) => {
          const active = location.pathname === it.to;
          return (
            <Link
              key={it.to}
              to={it.to}
              className={`flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium ${
                active ? 'bg-navy-900 text-white' : 'text-slate-700 hover:bg-slate-100'
              }`}
            >
              <it.icon size={18} />
              {it.label}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
};

export default Sidebar;
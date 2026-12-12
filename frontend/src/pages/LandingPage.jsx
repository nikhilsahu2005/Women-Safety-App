import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, MapPin, Users, History, AlertTriangle, CheckCircle } from 'lucide-react';

const LandingPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-b from-navy-950 to-navy-900 text-white">
      <nav className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4">
        <div className="flex items-center gap-2 font-bold">
          <Shield className="text-danger" /> Women Safety SOS
        </div>
        <div className="flex gap-2">
          <Link to="/login" className="rounded-lg px-4 py-2 text-sm font-medium hover:bg-white/10">Login</Link>
          <Link to="/register" className="rounded-lg bg-danger px-4 py-2 text-sm font-semibold text-white hover:bg-red-700">Register</Link>
        </div>
      </nav>

      <section className="mx-auto max-w-7xl px-4 py-20 text-center">
        <h1 className="text-4xl font-extrabold sm:text-5xl">Your Safety, One Tap Away</h1>
        <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-300">
          Women Safety SOS Alert System helps you quickly notify trusted emergency contacts with your live location during an emergency.
        </p>
        <div className="mt-8 flex justify-center gap-3">
          <Link to="/register" className="rounded-lg bg-danger px-6 py-3 font-semibold text-white hover:bg-red-700">Get Started</Link>
          <Link to="/login" className="rounded-lg border border-white/30 px-6 py-3 font-semibold hover:bg-white/10">Login</Link>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-12">
        <h2 className="mb-6 text-center text-2xl font-bold">How It Works</h2>
        <div className="grid gap-6 md:grid-cols-3">
          {[
            { icon: Users, title: 'Add Contacts', desc: 'Save trusted emergency contacts with email addresses.' },
            { icon: AlertTriangle, title: 'Trigger SOS', desc: 'Press the SOS button and confirm to send an alert.' },
            { icon: MapPin, title: 'Share Location', desc: 'Your live location is attached as a Google Maps link.' },
          ].map((f, i) => (
            <div key={i} className="rounded-2xl bg-white/10 p-6 backdrop-blur">
              <f.icon className="mb-3 text-danger" size={32} />
              <h3 className="font-semibold">{f.title}</h3>
              <p className="mt-1 text-sm text-slate-300">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-12">
        <h2 className="mb-6 text-center text-2xl font-bold">Features</h2>
        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
          {[
            { icon: Shield, title: 'Secure Auth', desc: 'JWT-based authentication with hashed passwords.' },
            { icon: Users, title: 'Contact Management', desc: 'Add, edit, and delete emergency contacts.' },
            { icon: MapPin, title: 'Location Sharing', desc: 'Browser geolocation with Google Maps links.' },
            { icon: History, title: 'Alert History', desc: 'Review past alerts and delivery status.' },
          ].map((f, i) => (
            <div key={i} className="rounded-2xl bg-white/5 p-6">
              <f.icon className="mb-3 text-danger" size={28} />
              <h3 className="font-semibold">{f.title}</h3>
              <p className="mt-1 text-sm text-slate-300">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="mx-auto max-w-3xl px-4 py-12 text-center">
        <div className="rounded-2xl bg-amber-500/10 p-6 text-amber-200">
          <AlertTriangle className="mx-auto mb-2" />
          <p className="text-sm">
            Disclaimer: This application does not replace official emergency services. In a life-threatening situation, contact your local emergency number immediately.
          </p>
        </div>
      </section>

      <footer className="border-t border-white/10 py-6 text-center text-sm text-slate-400">
        © {new Date().getFullYear()} Women Safety SOS Alert System
      </footer>
    </div>
  );
};

export default LandingPage;
import React from 'react';
import { Link } from 'react-router-dom';

const NotFound = () => (
  <div className="flex min-h-screen flex-col items-center justify-center bg-slate-50">
    <h1 className="text-6xl font-bold text-navy-900">404</h1>
    <p className="mt-2 text-slate-600">Page not found</p>
    <Link to="/" className="btn-primary mt-6">Go Home</Link>
  </div>
);

export default NotFound;
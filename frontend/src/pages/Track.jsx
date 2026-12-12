import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { MapPin, RefreshCw, AlertTriangle } from 'lucide-react';
import api from '../services/api.js';

const Track = () => {
  const { token } = useParams();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [lastUpdated, setLastUpdated] = useState(null);

  const load = async () => {
    try {
      const res = await api.get(`/track/${token}`);
      setData(res.data.tracking);
      setLastUpdated(new Date());
      setError(null);
    } catch (err) {
      setError(err.response?.data?.message || 'Tracking session not found');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
    const interval = setInterval(load, 5000);
    return () => clearInterval(interval);
  }, [token]);

  if (loading) return <div className="flex min-h-screen items-center justify-center">Loading tracking...</div>;
  if (error) return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-slate-50">
      <AlertTriangle className="text-danger" size={48} />
      <p className="mt-3 text-slate-600">{error}</p>
    </div>
  );

  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-slate-50 px-4">
      <div className="card w-full max-w-md text-center">
        <h1 className="text-2xl font-bold text-navy-900">Live SOS Tracking</h1>
        <p className="mt-1 text-sm text-slate-500">{data.message}</p>
        <div className="mt-4">
          <span className={`rounded-full px-3 py-1 text-xs font-semibold ${data.active ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-200 text-slate-600'}`}>
            {data.active ? 'Live' : 'Stopped'}
          </span>
        </div>
        {data.locationAvailable && data.locationLink ? (
          <>
            <div className="mt-4 flex items-center justify-center gap-2 text-slate-700">
              <MapPin size={18} />
              <span className="text-sm">{data.latitude?.toFixed(5)}, {data.longitude?.toFixed(5)}</span>
            </div>
            <a href={data.locationLink} target="_blank" rel="noopener noreferrer" className="btn-primary mt-4 w-full">
              Open in Google Maps
            </a>
          </>
        ) : (
          <p className="mt-4 text-sm text-slate-500">Location not available yet.</p>
        )}
        {data.policeStation && data.policeStation.name && (
          <div className="mt-4 rounded-lg bg-red-50 p-3 text-left text-sm">
            <p className="font-semibold text-red-700">Nearest Police Station</p>
            <p className="text-slate-700">{data.policeStation.name}{data.policeStation.distanceKm ? ` (${data.policeStation.distanceKm.toFixed(2)} km)` : ''}</p>
            {data.policeStation.phone && (
              <a href={`tel:${data.policeStation.phone}`} className="text-blue-600 hover:underline">Call: {data.policeStation.phone}</a>
            )}
            {data.policeStation.mapLink && (
              <div><a href={data.policeStation.mapLink} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">Open in Maps</a></div>
            )}
          </div>
        )}
        <p className="mt-4 text-xs text-slate-400">
          Last updated: {lastUpdated ? lastUpdated.toLocaleTimeString() : '—'} (auto-refresh every 5s)
        </p>
        <button onClick={load} className="mt-3 rounded-lg border border-slate-300 px-3 py-1 text-sm">
          <RefreshCw size={14} className="inline" /> Refresh
        </button>
      </div>
    </div>
  );
};

export default Track;
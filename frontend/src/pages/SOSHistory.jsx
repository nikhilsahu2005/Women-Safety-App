import React, { useState, useEffect, useContext } from 'react';
import { useSearchParams } from 'react-router-dom';
import api from '../services/api.js';
import { useToast } from '../components/Toast.jsx';
import AlertCard from '../components/AlertCard.jsx';
import Sidebar from '../components/Sidebar.jsx';
import LoadingSpinner from '../components/LoadingSpinner.jsx';

const SOSHistory = () => {
  const { show } = useToast();
  const [searchParams] = useSearchParams();
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [selected, setSelected] = useState(null);

  const load = async (p = 1) => {
    setLoading(true);
    try {
      const res = await api.get('/alerts', { params: { page: p, limit: 10 } });
      setAlerts(res.data.alerts);
      setTotalPages(res.data.totalPages || 1);
      setPage(p);
    } catch (err) {
      show(err.response?.data?.message || 'Failed to load history', 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(1); }, []);

  // If navigated with ?id=, open that alert
  useEffect(() => {
    const id = searchParams.get('id');
    if (id) {
      api.get(`/alerts/${id}`).then((res) => setSelected(res.data.alert)).catch(() => {});
    }
  }, [searchParams]);

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1">
        <div className="mx-auto max-w-5xl px-4 py-8">
          <h1 className="text-2xl font-bold text-navy-900">SOS History</h1>
          <p className="text-sm text-slate-500">Your previous emergency alerts.</p>

          {loading ? (
            <LoadingSpinner />
          ) : alerts.length === 0 ? (
            <div className="card mt-6 text-center text-sm text-slate-500">No alerts recorded yet.</div>
          ) : (
            <>
              <div className="mt-6 grid gap-4 md:grid-cols-2">
                {alerts.map((a) => (
                  <AlertCard key={a._id} alert={a} onView={setSelected} />
                ))}
              </div>
              <div className="mt-6 flex items-center justify-center gap-2">
                <button disabled={page <= 1} onClick={() => load(page - 1)} className="rounded-lg border border-slate-300 px-3 py-1 text-sm disabled:opacity-40">Prev</button>
                <span className="text-sm text-slate-600">Page {page} of {totalPages}</span>
                <button disabled={page >= totalPages} onClick={() => load(page + 1)} className="rounded-lg border border-slate-300 px-3 py-1 text-sm disabled:opacity-40">Next</button>
              </div>
            </>
          )}
        </div>
      </div>

      {selected && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 p-4">
          <div className="w-full max-w-lg rounded-2xl bg-white p-6 shadow-soft">
            <h3 className="mb-3 text-lg font-semibold text-navy-900">Alert Details</h3>
            <div className="space-y-2 text-sm">
              <p><strong>ID:</strong> {selected._id}</p>
              <p><strong>Time:</strong> {new Date(selected.createdAt).toLocaleString()}</p>
              <p><strong>Message:</strong> {selected.message}</p>
              <p><strong>Status:</strong> {selected.status}</p>
              <p><strong>Location:</strong> {selected.locationAvailable ? `${selected.latitude}, ${selected.longitude}` : 'Not available'}</p>
              {selected.locationLink && (
                <a href={selected.locationLink} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">Open Google Maps</a>
              )}
            </div>
            {selected.nearestPoliceStation && selected.nearestPoliceStation.name && (
              <div className="mt-3 rounded-lg bg-red-50 p-3 text-sm">
                <p className="font-semibold text-red-700">Nearest Police Station</p>
                <p>{selected.nearestPoliceStation.name}{selected.nearestPoliceStation.distanceKm ? ` (${selected.nearestPoliceStation.distanceKm.toFixed(2)} km)` : ''}</p>
                {selected.nearestPoliceStation.phone && <p>Phone: {selected.nearestPoliceStation.phone}</p>}
                {selected.nearestPoliceStation.address && <p>Address: {selected.nearestPoliceStation.address}</p>}
                {selected.nearestPoliceStation.mapLink && <a href={selected.nearestPoliceStation.mapLink} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">Open in Maps</a>}
              </div>
            )}
            <div className="mt-4">
              <h4 className="mb-2 font-semibold">Notification Results</h4>
              <ul className="space-y-1 text-xs">
                {(selected.notificationResults || []).map((r, i) => (
                  <li key={i} className={`rounded p-2 ${r.status === 'sent' ? 'bg-emerald-50 text-emerald-700' : 'bg-red-50 text-red-700'}`}>
                    {r.recipient} — {r.status}{r.error ? ` (${r.error})` : ''}
                  </li>
                ))}
              </ul>
            </div>
            <button onClick={() => setSelected(null)} className="btn-primary mt-4 w-full">Close</button>
          </div>
        </div>
      )}
    </div>
  );
};

export default SOSHistory;
import React, { useState, useEffect, useContext, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Users, AlertTriangle, MapPin, RefreshCw } from 'lucide-react';
import { SocketContext } from '../context/SocketContext.jsx';
import api from '../services/api.js';
import { useToast } from '../components/Toast.jsx';
import SOSButton from '../components/SOSButton.jsx';
import AlertCard from '../components/AlertCard.jsx';
import Sidebar from '../components/Sidebar.jsx';
import LoadingSpinner from '../components/LoadingSpinner.jsx';

const Dashboard = () => {
  const socket = useContext(SocketContext);
  const { show } = useToast();
  const navigate = useNavigate();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [sosLoading, setSosLoading] = useState(false);
  const [locationStatus, setLocationStatus] = useState('Not requested');
  const watchRef = useRef(null);
  const lastSentRef = useRef(0);

  const load = async () => {
    setLoading(true);
    try {
      const res = await api.get('/dashboard');
      setData(res.data.dashboard);
    } catch (err) {
      show(err.response?.data?.message || 'Failed to load dashboard', 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, []);
  useEffect(() => {
    return () => {
      if (watchRef.current) navigator.geolocation.clearWatch(watchRef.current);
    };
  }, []);

  useEffect(() => {
    if (!socket) return;
    const handler = () => load();
    socket.on('sos:created', handler);
    return () => socket.off('sos:created', handler);
  }, [socket]);

  const triggerSos = async () => {
    setSosLoading(true);
    setLocationStatus('Requesting location...');
    let latitude = null;
    let longitude = null;
    let locationAvailable = false;

    if (!navigator.geolocation) {
      setLocationStatus('Geolocation not supported');
    } else {
      try {
        const pos = await new Promise((resolve, reject) => {
          navigator.geolocation.getCurrentPosition(resolve, reject, {
            enableHighAccuracy: true,
            timeout: 15000,
            maximumAge: 0,
          });
        });
        latitude = pos.coords.latitude;
        longitude = pos.coords.longitude;
        locationAvailable = true;
        setLocationStatus(`Location obtained (${latitude.toFixed(4)}, ${longitude.toFixed(4)})`);
      } catch (err) {
        if (err.code === 1) setLocationStatus('Location permission denied');
        else if (err.code === 2) setLocationStatus('Location unavailable');
        else if (err.code === 3) setLocationStatus('Location request timed out');
        else setLocationStatus('Could not obtain location');
      }
    }

    try {
      const payload = { message: 'I need emergency assistance.' };
      if (locationAvailable) {
        payload.latitude = latitude;
        payload.longitude = longitude;
        payload.locationLink = `https://www.google.com/maps?q=${latitude},${longitude}`;
      }
      const res = await api.post('/sos', payload);
      const d = res.data;
      if (d.alert && d.alert.sentCount > 0 && d.alert.failedCount === 0) {
        show('SOS alert sent to all contacts', 'success');
      } else if (d.alert && d.alert.sentCount > 0) {
        show(d.message, 'info');
      } else {
        show(d.message || 'SOS saved but notifications failed', 'error');
      }
      // Start live location sharing if location was available
      if (d.alert && d.alert.id && locationAvailable) {
        if (watchRef.current) navigator.geolocation.clearWatch(watchRef.current);
        watchRef.current = navigator.geolocation.watchPosition(
          (pos) => {
            const now = Date.now();
            if (now - lastSentRef.current < 10000) return;
            lastSentRef.current = now;
            api.put(`/sos/${d.alert.id}/location`, {
              latitude: pos.coords.latitude,
              longitude: pos.coords.longitude,
            }).catch(() => {});
          },
          () => {},
          { enableHighAccuracy: true, maximumAge: 5000, timeout: 15000 }
        );
        show(`Live tracking link: ${d.alert.trackingLink}`, 'info');
      }
      await load();
    } catch (err) {
      show(err.response?.data?.message || 'SOS request failed', 'error');
    } finally {
      setSosLoading(false);
    }
  };

  if (loading || !data) {
    return (
      <div className="flex min-h-screen">
        <Sidebar />
        <div className="flex-1"><LoadingSpinner fullScreen /></div>
      </div>
    );
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1">
        <div className="mx-auto max-w-5xl px-4 py-8">
          <h1 className="text-2xl font-bold text-navy-900">Welcome, {data.userName}</h1>
          <p className="text-sm text-slate-500">Your safety dashboard</p>

          <div className="mt-6 grid gap-4 sm:grid-cols-3">
            <div className="card">
              <div className="flex items-center gap-3">
                <Users className="text-navy-900" />
                <div>
                  <p className="text-xs text-slate-500">Emergency Contacts</p>
                  <p className="text-2xl font-bold">{data.contactCount}</p>
                </div>
              </div>
            </div>
            <div className="card">
              <div className="flex items-center gap-3">
                <AlertTriangle className="text-danger" />
                <div>
                  <p className="text-xs text-slate-500">Total SOS Alerts</p>
                  <p className="text-2xl font-bold">{data.alertCount}</p>
                </div>
              </div>
            </div>
            <div className="card">
              <div className="flex items-center gap-3">
                <MapPin className="text-navy-900" />
                <div>
                  <p className="text-xs text-slate-500">Location Status</p>
                  <p className="text-sm font-medium">{locationStatus}</p>
                </div>
              </div>
            </div>
          </div>

          <div className="mt-8 flex flex-col items-center">
            <SOSButton onTrigger={triggerSos} loading={sosLoading} />
          </div>

          <div className="mt-8 flex gap-3">
            <button onClick={() => navigate('/contacts')} className="btn-primary">Manage Contacts</button>
            <button onClick={() => navigate('/history')} className="rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium hover:bg-slate-50">View History</button>
            <button onClick={load} className="rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium hover:bg-slate-50">
              <RefreshCw size={14} className="inline" /> Refresh
            </button>
          </div>

          <div className="mt-8">
            <h2 className="mb-3 text-lg font-semibold text-navy-900">Recent Alerts</h2>
            {data.recentAlerts.length === 0 ? (
              <div className="card text-center text-sm text-slate-500">No alerts yet. Stay safe.</div>
            ) : (
              <div className="grid gap-4 md:grid-cols-2">
                {data.recentAlerts.map((a) => (
                  <AlertCard key={a._id} alert={a} onView={(al) => navigate(`/history?id=${al._id}`)} />
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
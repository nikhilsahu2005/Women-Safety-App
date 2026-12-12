import React from 'react';
import { MapPin, Clock, AlertTriangle } from 'lucide-react';

const AlertCard = ({ alert, onView }) => {
  const sent = (alert.notificationResults || []).filter((r) => r.status === 'sent').length;
  const failed = (alert.notificationResults || []).filter((r) => r.status === 'failed').length;
  return (
    <div className="card">
      <div className="mb-3 flex items-start justify-between gap-2">
        <div>
          <p className="text-xs text-slate-500">Alert ID: {alert._id || alert.id}</p>
          <p className="font-semibold text-navy-900">{new Date(alert.createdAt).toLocaleString()}</p>
        </div>
        <span className={`rounded-full px-2 py-1 text-xs font-semibold ${alert.status === 'completed' ? 'bg-emerald-100 text-emerald-700' : alert.status === 'failed' ? 'bg-red-100 text-red-700' : 'bg-amber-100 text-amber-700'}`}>
          {alert.status}
        </span>
      </div>
      <p className="mb-2 text-sm text-slate-700">{alert.message}</p>
      <div className="mb-3 flex flex-wrap gap-3 text-xs text-slate-500">
        <span className="flex items-center gap-1">
          <MapPin size={12} /> {alert.locationAvailable ? 'Location attached' : 'No location'}
        </span>
        <span className="flex items-center gap-1">
          <Clock size={12} /> {sent} sent, {failed} failed
        </span>
      </div>
      {alert.locationLink && (
        <a href={alert.locationLink} target="_blank" rel="noopener noreferrer" className="mb-3 block text-xs text-blue-600 hover:underline">
          Open Google Maps link
        </a>
      )}
      <button onClick={() => onView(alert)} className="btn-primary w-full text-sm">View Details</button>
    </div>
  );
};

export default AlertCard;
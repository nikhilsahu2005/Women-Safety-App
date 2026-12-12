import React, { useState } from 'react';
import { AlertTriangle } from 'lucide-react';
import ConfirmDialog from './ConfirmDialog.jsx';

const SOSButton = ({ onTrigger, loading }) => {
  const [open, setOpen] = useState(false);

  const handleConfirm = async () => {
    setOpen(false);
    await onTrigger();
  };

  return (
    <>
      <div className="flex flex-col items-center gap-4">
        <button
          onClick={() => setOpen(true)}
          disabled={loading}
          className="sos-pulse flex h-44 w-44 items-center justify-center rounded-full bg-danger text-white shadow-2xl transition hover:scale-105 disabled:opacity-60"
          aria-label="Trigger SOS"
        >
          <span className="text-3xl font-black tracking-wider">SOS</span>
        </button>
        <p className="text-sm text-slate-600">Press to alert your emergency contacts</p>
      </div>
      <ConfirmDialog
        open={open}
        title="Send Emergency Alert?"
        message="This will send an SOS notification with your location (if available) to all your configured emergency contacts. Continue?"
        confirmLabel="Send SOS"
        cancelLabel="Cancel"
        danger
        onConfirm={handleConfirm}
        onCancel={() => setOpen(false)}
      />
    </>
  );
};

export default SOSButton;
import React from 'react';
import { Pencil, Trash2, Mail, Phone, Users } from 'lucide-react';

const ContactCard = ({ contact, onEdit, onDelete }) => {
  return (
    <div className="card flex flex-col gap-3">
      <div className="flex items-start justify-between">
        <div>
          <h3 className="font-semibold text-navy-900">{contact.name}</h3>
          <p className="text-xs text-slate-500">{contact.relationship}</p>
        </div>
        <div className="flex gap-1">
          <button onClick={() => onEdit(contact)} className="rounded-lg p-2 text-slate-600 hover:bg-slate-100" aria-label="Edit">
            <Pencil size={16} />
          </button>
          <button onClick={() => onDelete(contact)} className="rounded-lg p-2 text-red-600 hover:bg-red-50" aria-label="Delete">
            <Trash2 size={16} />
          </button>
        </div>
      </div>
      <div className="space-y-1 text-sm text-slate-600">
        <div className="flex items-center gap-2"><Mail size={14} /> {contact.email}</div>
        <div className="flex items-center gap-2"><Phone size={14} /> {contact.phone}</div>
      </div>
    </div>
  );
};

export default ContactCard;
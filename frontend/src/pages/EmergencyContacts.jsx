import React, { useState, useEffect } from 'react';
import api from '../services/api.js';
import { useToast } from '../components/Toast.jsx';
import ContactCard from '../components/ContactCard.jsx';
import ConfirmDialog from '../components/ConfirmDialog.jsx';
import Sidebar from '../components/Sidebar.jsx';
import LoadingSpinner from '../components/LoadingSpinner.jsx';

const empty = { name: '', email: '', phone: '', relationship: '' };

const EmergencyContacts = () => {
  const { show } = useToast();
  const [contacts, setContacts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [form, setForm] = useState(empty);
  const [editing, setEditing] = useState(null);
  const [saving, setSaving] = useState(false);
  const [toDelete, setToDelete] = useState(null);

  const load = async () => {
    setLoading(true);
    try {
      const res = await api.get('/contacts');
      setContacts(res.data.contacts);
    } catch (err) {
      show(err.response?.data?.message || 'Failed to load contacts', 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, []);

  const submit = async (e) => {
    e.preventDefault();
    if (!form.name || !form.email || !form.phone || !form.relationship) {
      show('All fields are required', 'error');
      return;
    }
    setSaving(true);
    try {
      if (editing) {
        await api.put(`/contacts/${editing}`, form);
        show('Contact updated', 'success');
      } else {
        await api.post('/contacts', form);
        show('Contact added', 'success');
      }
      setForm(empty);
      setEditing(null);
      await load();
    } catch (err) {
      show(err.response?.data?.message || 'Save failed', 'error');
    } finally {
      setSaving(false);
    }
  };

  const startEdit = (c) => {
    setEditing(c._id);
    setForm({ name: c.name, email: c.email, phone: c.phone, relationship: c.relationship });
  };

  const cancelEdit = () => {
    setEditing(null);
    setForm(empty);
  };

  const confirmDelete = async () => {
    try {
      await api.delete(`/contacts/${toDelete._id}`);
      show('Contact deleted', 'success');
      setToDelete(null);
      await load();
    } catch (err) {
      show(err.response?.data?.message || 'Delete failed', 'error');
    }
  };

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1">
        <div className="mx-auto max-w-5xl px-4 py-8">
          <h1 className="text-2xl font-bold text-navy-900">Emergency Contacts</h1>
          <p className="text-sm text-slate-500">Manage the people who receive your SOS alerts.</p>

          <div className="card mt-6">
            <h2 className="mb-4 text-lg font-semibold">{editing ? 'Edit Contact' : 'Add Contact'}</h2>
            <form onSubmit={submit} className="grid gap-4 sm:grid-cols-2">
              <div>
                <label className="label">Name</label>
                <input className="input" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
              </div>
              <div>
                <label className="label">Email</label>
                <input className="input" type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
              </div>
              <div>
                <label className="label">Phone</label>
                <input className="input" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })} />
              </div>
              <div>
                <label className="label">Relationship</label>
                <input className="input" value={form.relationship} onChange={(e) => setForm({ ...form, relationship: e.target.value })} />
              </div>
              <div className="sm:col-span-2 flex gap-2">
                <button type="submit" disabled={saving} className="btn-primary">{saving ? 'Saving...' : editing ? 'Update' : 'Add'}</button>
                {editing && <button type="button" onClick={cancelEdit} className="rounded-lg border border-slate-300 px-4 py-2 text-sm">Cancel</button>}
              </div>
            </form>
          </div>

          <div className="mt-6">
            {loading ? (
              <LoadingSpinner />
            ) : contacts.length === 0 ? (
              <div className="card text-center text-sm text-slate-500">No contacts yet. Add your first emergency contact.</div>
            ) : (
              <div className="grid gap-4 md:grid-cols-2">
                {contacts.map((c) => (
                  <ContactCard key={c._id} contact={c} onEdit={startEdit} onDelete={setToDelete} />
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
      <ConfirmDialog
        open={!!toDelete}
        title="Delete Contact?"
        message={`Remove ${toDelete?.name} from your emergency contacts?`}
        confirmLabel="Delete"
        danger
        onConfirm={confirmDelete}
        onCancel={() => setToDelete(null)}
      />
    </div>
  );
};

export default EmergencyContacts;
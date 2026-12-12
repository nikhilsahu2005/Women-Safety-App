import React, { useState, useContext, useEffect } from 'react';
import api from '../services/api.js';
import { AuthContext } from '../context/AuthContext.jsx';
import { useToast } from '../components/Toast.jsx';
import Sidebar from '../components/Sidebar.jsx';
import LoadingSpinner from '../components/LoadingSpinner.jsx';

const Profile = () => {
  const { user, updateProfile, changePassword } = useContext(AuthContext);
  const { show } = useToast();
  const [form, setForm] = useState({ name: '', email: '', phone: '' });
  const [pw, setPw] = useState({ currentPassword: '', newPassword: '', confirmPassword: '' });
  const [saving, setSaving] = useState(false);
  const [savingPw, setSavingPw] = useState(false);

  useEffect(() => {
    if (user) setForm({ name: user.name, email: user.email, phone: user.phone });
  }, [user]);

  const saveProfile = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      await updateProfile(form);
      show('Profile updated', 'success');
    } catch (err) {
      show(err.response?.data?.message || 'Update failed', 'error');
    } finally {
      setSaving(false);
    }
  };

  const savePassword = async (e) => {
    e.preventDefault();
    if (pw.newPassword !== pw.confirmPassword) {
      show('New passwords do not match', 'error');
      return;
    }
    setSavingPw(true);
    try {
      await changePassword(pw);
      show('Password changed', 'success');
      setPw({ currentPassword: '', newPassword: '', confirmPassword: '' });
    } catch (err) {
      show(err.response?.data?.message || 'Change failed', 'error');
    } finally {
      setSavingPw(false);
    }
  };

  if (!user) return <LoadingSpinner fullScreen />;

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1">
        <div className="mx-auto max-w-3xl px-4 py-8">
          <h1 className="text-2xl font-bold text-navy-900">Profile</h1>
          <p className="text-sm text-slate-500">Manage your account information.</p>

          <div className="card mt-6">
            <h2 className="mb-4 text-lg font-semibold">Account Details</h2>
            <form onSubmit={saveProfile} className="space-y-4">
              <div>
                <label className="label">Full Name</label>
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
              <button type="submit" disabled={saving} className="btn-primary">{saving ? 'Saving...' : 'Save Changes'}</button>
            </form>
          </div>

          <div className="card mt-6">
            <h2 className="mb-4 text-lg font-semibold">Change Password</h2>
            <form onSubmit={savePassword} className="space-y-4">
              <div>
                <label className="label">Current Password</label>
                <input className="input" type="password" value={pw.currentPassword} onChange={(e) => setPw({ ...pw, currentPassword: e.target.value })} />
              </div>
              <div>
                <label className="label">New Password</label>
                <input className="input" type="password" value={pw.newPassword} onChange={(e) => setPw({ ...pw, newPassword: e.target.value })} />
              </div>
              <div>
                <label className="label">Confirm New Password</label>
                <input className="input" type="password" value={pw.confirmPassword} onChange={(e) => setPw({ ...pw, confirmPassword: e.target.value })} />
              </div>
              <button type="submit" disabled={savingPw} className="btn-primary">{savingPw ? 'Changing...' : 'Change Password'}</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;
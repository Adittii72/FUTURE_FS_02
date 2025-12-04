import { useState } from 'react';

function Security() {
  const [marketingEmails, setMarketingEmails] = useState(true);

  const handleExportData = () => {
    alert('Your data export request has been received. You will receive an email with your data within 24 hours.');
  };

  const handleDeleteAccount = () => {
    if (confirm('Are you sure you want to delete your account? This action cannot be undone.')) {
      alert('Account deletion request submitted. You will receive a confirmation email.');
    }
  };

  return (
    <div className="profile-section">
      <h2>Security & Privacy</h2>
      <p className="section-description">Manage your privacy settings</p>

      <div className="security-section">
        <h3>Email Preferences</h3>
        <label className="checkbox-label">
          <input
            type="checkbox"
            checked={marketingEmails}
            onChange={(e) => setMarketingEmails(e.target.checked)}
          />
          <span>Receive marketing emails and special offers</span>
        </label>
      </div>

      <div className="security-section">
        <h3>Data & Privacy</h3>
        <div className="security-actions">
          <button className="btn btn-outline" onClick={handleExportData}>
            📥 Export My Data
          </button>
          <p className="help-text">Download a copy of your account data</p>
        </div>
      </div>

      <div className="security-section danger-zone">
        <h3>Danger Zone</h3>
        <div className="security-actions">
          <button className="btn btn-danger" onClick={handleDeleteAccount}>
            🗑️ Delete Account
          </button>
          <p className="help-text">Permanently delete your account and all data</p>
        </div>
      </div>
    </div>
  );
}

export default Security;

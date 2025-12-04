import { useState, useEffect } from 'react';
import api from '../../services/api';

function Addresses() {
  const [addresses, setAddresses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingId, setEditingId] = useState(null);
  const [formData, setFormData] = useState({
    full_name: '',
    phone: '',
    address_line1: '',
    address_line2: '',
    city: '',
    state: '',
    zip_code: '',
    country: 'India',
    address_type: 'home',
    is_default: false
  });

  useEffect(() => {
    loadAddresses();
  }, []);

  const loadAddresses = async () => {
    try {
      const response = await api.get('/accounts/addresses/');
      // Ensure we always set an array
      const data = Array.isArray(response.data) ? response.data : [];
      setAddresses(data);
    } catch (error) {
      console.error('Error loading addresses:', error);
      // Fallback to localStorage
      const saved = JSON.parse(localStorage.getItem('addresses') || '[]');
      setAddresses(Array.isArray(saved) ? saved : []);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    try {
      if (editingId) {
        await api.put(`/accounts/addresses/${editingId}/`, formData);
      } else {
        await api.post('/accounts/addresses/', formData);
      }
      loadAddresses();
      resetForm();
    } catch (error) {
      // Fallback to localStorage
      const newAddress = { ...formData, id: Date.now() };
      const updated = editingId 
        ? addresses.map(a => a.id === editingId ? { ...formData, id: editingId } : a)
        : [...addresses, newAddress];
      setAddresses(updated);
      localStorage.setItem('addresses', JSON.stringify(updated));
      resetForm();
    }
  };

  const handleDelete = async (id) => {
    if (!confirm('Delete this address?')) return;
    
    try {
      await api.delete(`/accounts/addresses/${id}/`);
      loadAddresses();
    } catch (error) {
      const updated = addresses.filter(a => a.id !== id);
      setAddresses(updated);
      localStorage.setItem('addresses', JSON.stringify(updated));
    }
  };

  const handleEdit = (address) => {
    setFormData(address);
    setEditingId(address.id);
    setShowForm(true);
  };

  const resetForm = () => {
    setFormData({
      full_name: '',
      phone: '',
      address_line1: '',
      address_line2: '',
      city: '',
      state: '',
      zip_code: '',
      country: 'India',
      address_type: 'home',
      is_default: false
    });
    setEditingId(null);
    setShowForm(false);
  };

  return (
    <div className="profile-section">
      <div className="section-header">
        <div>
          <h2>Saved Addresses</h2>
          <p className="section-description">Manage your delivery addresses</p>
        </div>
        <button className="btn btn-primary" onClick={() => setShowForm(!showForm)}>
          {showForm ? 'Cancel' : '+ Add Address'}
        </button>
      </div>

      {showForm && (
        <form onSubmit={handleSubmit} className="address-form card">
          <div className="form-row">
            <div className="form-group">
              <label>Full Name</label>
              <input
                type="text"
                value={formData.full_name}
                onChange={(e) => setFormData({...formData, full_name: e.target.value})}
                required
              />
            </div>
            <div className="form-group">
              <label>Phone</label>
              <input
                type="tel"
                value={formData.phone}
                onChange={(e) => setFormData({...formData, phone: e.target.value})}
                required
              />
            </div>
          </div>

          <div className="form-group">
            <label>Address Line 1</label>
            <input
              type="text"
              value={formData.address_line1}
              onChange={(e) => setFormData({...formData, address_line1: e.target.value})}
              required
            />
          </div>

          <div className="form-group">
            <label>Address Line 2 (Optional)</label>
            <input
              type="text"
              value={formData.address_line2}
              onChange={(e) => setFormData({...formData, address_line2: e.target.value})}
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>City</label>
              <input
                type="text"
                value={formData.city}
                onChange={(e) => setFormData({...formData, city: e.target.value})}
                required
              />
            </div>
            <div className="form-group">
              <label>State</label>
              <input
                type="text"
                value={formData.state}
                onChange={(e) => setFormData({...formData, state: e.target.value})}
                required
              />
            </div>
            <div className="form-group">
              <label>ZIP Code</label>
              <input
                type="text"
                value={formData.zip_code}
                onChange={(e) => setFormData({...formData, zip_code: e.target.value})}
                required
              />
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Address Type</label>
              <select
                value={formData.address_type}
                onChange={(e) => setFormData({...formData, address_type: e.target.value})}
              >
                <option value="home">Home</option>
                <option value="work">Work</option>
                <option value="other">Other</option>
              </select>
            </div>
            <div className="form-group checkbox-group">
              <label>
                <input
                  type="checkbox"
                  checked={formData.is_default}
                  onChange={(e) => setFormData({...formData, is_default: e.target.checked})}
                />
                Set as default address
              </label>
            </div>
          </div>

          <div className="form-actions">
            <button type="submit" className="btn btn-primary">
              {editingId ? 'Update Address' : 'Save Address'}
            </button>
            <button type="button" className="btn btn-outline" onClick={resetForm}>
              Cancel
            </button>
          </div>
        </form>
      )}

      <div className="addresses-list">
        {loading ? (
          <p>Loading addresses...</p>
        ) : addresses.length === 0 ? (
          <div className="empty-state">
            <p>No saved addresses yet</p>
            <button className="btn btn-primary" onClick={() => setShowForm(true)}>
              Add Your First Address
            </button>
          </div>
        ) : (
          addresses.map(address => (
            <div key={address.id} className="address-card card">
              {address.is_default && <span className="default-badge">Default</span>}
              <h4>{address.full_name}</h4>
              <p>{address.address_line1}</p>
              {address.address_line2 && <p>{address.address_line2}</p>}
              <p>{address.city}, {address.state} {address.zip_code}</p>
              <p>Phone: {address.phone}</p>
              <div className="address-actions">
                <button className="btn-link" onClick={() => handleEdit(address)}>Edit</button>
                <button className="btn-link danger" onClick={() => handleDelete(address.id)}>Delete</button>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default Addresses;

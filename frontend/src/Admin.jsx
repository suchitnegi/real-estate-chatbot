import React, { useState } from 'react';

export default function Admin() {
  const [formData, setFormData] = useState({
    property_name: '',
    price: '',
    location: '',
    amenities: '',
    property_type: 'Residential',
    additional_information: ''
  });
  const [status, setStatus] = useState({ type: '', message: '' });
  const [isLoading, setIsLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setStatus({ type: '', message: '' });

    try {
      const payload = {
        ...formData,
        price: parseFloat(formData.price),
        amenities: formData.amenities.split(',').map(item => item.trim()).filter(Boolean)
      };

      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/admin/upload-property`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        throw new Error('Failed to upload property');
      }

      setStatus({ type: 'success', message: 'Property uploaded successfully!' });
      setFormData({
        property_name: '',
        price: '',
        location: '',
        amenities: '',
        property_type: 'Residential',
        additional_information: ''
      });
    } catch (error) {
      setStatus({ type: 'error', message: error.message || 'An error occurred' });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="admin-container">
      <div className="admin-card">
        <h2>Add New Property</h2>
        
        {status.message && (
          <div className={status.type === 'success' ? 'success-msg' : 'error-msg'}>
            {status.message}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Property Name</label>
            <input
              type="text"
              name="property_name"
              value={formData.property_name}
              onChange={handleChange}
              required
              placeholder="e.g. Luxury Villa in Beverly Hills"
            />
          </div>

          <div className="form-group">
            <label>Price</label>
            <input
              type="number"
              name="price"
              value={formData.price}
              onChange={handleChange}
              required
              min="0"
              placeholder="e.g. 5000000"
            />
          </div>

          <div className="form-group">
            <label>Location</label>
            <input
              type="text"
              name="location"
              value={formData.location}
              onChange={handleChange}
              required
              placeholder="e.g. Beverly Hills, CA"
            />
          </div>

          <div className="form-group">
            <label>Property Type</label>
            <select
              name="property_type"
              value={formData.property_type}
              onChange={handleChange}
            >
              <option value="Residential">Residential</option>
              <option value="Commercial">Commercial</option>
            </select>
          </div>

          <div className="form-group">
            <label>Amenities (comma separated)</label>
            <input
              type="text"
              name="amenities"
              value={formData.amenities}
              onChange={handleChange}
              required
              placeholder="e.g. Pool, Gym, Smart Home"
            />
          </div>

          <div className="form-group">
            <label>Additional Information</label>
            <textarea
              name="additional_information"
              value={formData.additional_information}
              onChange={handleChange}
              rows="4"
              placeholder="Any other details about the property..."
            ></textarea>
          </div>

          <button type="submit" className="submit-btn" disabled={isLoading}>
            {isLoading ? 'Uploading...' : 'Upload Property Data'}
          </button>
        </form>
      </div>
    </div>
  );
}

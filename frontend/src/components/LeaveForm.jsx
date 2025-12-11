import { useState } from 'react';
import './LeaveForm.css';

function LeaveForm({ onSubmit }) {
    const [formData, setFormData] = useState({
        student_id: 1,
        reason: '',
        start_date: '',
        end_date: '',
    });
    const [submitting, setSubmitting] = useState(false);
    const [success, setSuccess] = useState(false);

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setSubmitting(true);
        const result = await onSubmit(formData);
        setSubmitting(false);
        if (result) {
            setSuccess(true);
            setFormData({ ...formData, reason: '', start_date: '', end_date: '' });
            setTimeout(() => setSuccess(false), 3000);
        }
    };

    return (
        <form className="leave-form" onSubmit={handleSubmit}>
            {success && <div className="success-message">✅ Leave request submitted!</div>}

            <div className="form-group">
                <label htmlFor="reason">Reason for Leave</label>
                <textarea
                    id="reason"
                    name="reason"
                    value={formData.reason}
                    onChange={handleChange}
                    placeholder="Describe why you need leave..."
                    required
                />
            </div>

            <div className="form-row">
                <div className="form-group">
                    <label htmlFor="start_date">Start Date</label>
                    <input
                        type="date"
                        id="start_date"
                        name="start_date"
                        value={formData.start_date}
                        onChange={handleChange}
                        required
                    />
                </div>

                <div className="form-group">
                    <label htmlFor="end_date">End Date</label>
                    <input
                        type="date"
                        id="end_date"
                        name="end_date"
                        value={formData.end_date}
                        onChange={handleChange}
                        required
                    />
                </div>
            </div>

            <button type="submit" className="submit-btn" disabled={submitting}>
                {submitting ? 'Submitting...' : '🚀 Submit Request'}
            </button>
        </form>
    );
}

export default LeaveForm;

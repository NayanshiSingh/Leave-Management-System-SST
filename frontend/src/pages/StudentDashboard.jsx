import { useState, useEffect } from 'react';
import LeaveForm from '../components/LeaveForm';
import LeaveTable from '../components/LeaveTable';
import './StudentDashboard.css';

const API_URL = 'http://localhost:8000';
const STUDENT_ID = 1; // Mock student ID

function StudentDashboard() {
    const [leaves, setLeaves] = useState([]);
    const [loading, setLoading] = useState(true);

    const fetchLeaves = async () => {
        try {
            const res = await fetch(`${API_URL}/me/leave-requests?student_id=${STUDENT_ID}`);
            const data = await res.json();
            setLeaves(data);
        } catch (err) {
            console.error('Failed to fetch leaves:', err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchLeaves();
    }, []);

    const handleSubmit = async (formData) => {
        try {
            const res = await fetch(`${API_URL}/me/leave-requests?student_id=${STUDENT_ID}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData),
            });
            if (res.ok) {
                fetchLeaves();
                return true;
            }
        } catch (err) {
            console.error('Failed to submit:', err);
        }
        return false;
    };

    return (
        <div className="dashboard student-dashboard">
            <header className="dashboard-header">
                <h1>🎓 Student Dashboard</h1>
                <p>Submit and track your leave requests</p>
            </header>

            <div className="dashboard-content">
                <section className="form-section">
                    <h2>📝 New Leave Request</h2>
                    <LeaveForm onSubmit={handleSubmit} />
                </section>

                <section className="history-section">
                    <h2>📋 Leave History</h2>
                    {loading ? (
                        <p className="loading">Loading...</p>
                    ) : (
                        <LeaveTable leaves={leaves} showActions={false} />
                    )}
                </section>
            </div>
        </div>
    );
}

export default StudentDashboard;

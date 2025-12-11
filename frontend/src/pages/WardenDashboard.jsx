import { useState, useEffect } from 'react';
import LeaveTable from '../components/LeaveTable';
import './WardenDashboard.css';

const API_URL = 'http://localhost:8000';

function WardenDashboard() {
    const [leaves, setLeaves] = useState([]);
    const [loading, setLoading] = useState(true);

    const fetchLeaves = async () => {
        try {
            const res = await fetch(`${API_URL}/warden/leave-requests`);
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

    const handleDecision = async (leaveId, decision) => {
        try {
            const res = await fetch(`${API_URL}/warden/leave-requests/${leaveId}/decide`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ decision }),
            });
            if (res.ok) {
                fetchLeaves();
            }
        } catch (err) {
            console.error('Failed to decide:', err);
        }
    };

    return (
        <div className="dashboard warden-dashboard">
            <header className="dashboard-header">
                <h1>🛡️ Warden Dashboard</h1>
                <p>Review and manage student leave requests</p>
            </header>

            <div className="dashboard-content">
                <section className="requests-section">
                    <h2>📋 All Leave Requests</h2>
                    {loading ? (
                        <p className="loading">Loading...</p>
                    ) : (
                        <LeaveTable
                            leaves={leaves}
                            showActions={true}
                            onDecision={handleDecision}
                        />
                    )}
                </section>
            </div>
        </div>
    );
}

export default WardenDashboard;

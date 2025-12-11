import './LeaveTable.css';

function LeaveTable({ leaves, showActions, onDecision }) {
    const getStatusBadge = (status) => {
        const badges = {
            PENDING_PARENT_APPROVAL: { label: '⏳ Pending Parent', class: 'pending' },
            MESSAGE_SENT_TO_PARENT: { label: '📤 Sent to Parent', class: 'sent' },
            PARENT_APPROVED: { label: '✅ Parent Approved', class: 'approved' },
            PARENT_REJECTED: { label: '❌ Parent Rejected', class: 'rejected' },
            LEAVE_GRANTED: { label: '🎉 Granted', class: 'granted' },
            LEAVE_REJECTED: { label: '🚫 Rejected', class: 'rejected' },
        };
        return badges[status] || { label: status, class: 'default' };
    };

    const formatDate = (dateStr) => {
        return new Date(dateStr).toLocaleDateString('en-IN', {
            day: 'numeric',
            month: 'short',
            year: 'numeric',
        });
    };

    if (leaves.length === 0) {
        return <p className="no-data">No leave requests found.</p>;
    }

    return (
        <div className="table-container">
            <table className="leave-table">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Reason</th>
                        <th>From</th>
                        <th>To</th>
                        <th>Status</th>
                        {showActions && <th>Actions</th>}
                    </tr>
                </thead>
                <tbody>
                    {leaves.map((leave) => {
                        const badge = getStatusBadge(leave.status);
                        return (
                            <tr key={leave.id}>
                                <td>#{leave.id}</td>
                                <td className="reason-cell">{leave.reason}</td>
                                <td>{formatDate(leave.start_date)}</td>
                                <td>{formatDate(leave.end_date)}</td>
                                <td>
                                    <span className={`status-badge ${badge.class}`}>
                                        {badge.label}
                                    </span>
                                </td>
                                {showActions && (
                                    <td className="actions-cell">
                                        {leave.status !== 'LEAVE_GRANTED' && leave.status !== 'LEAVE_REJECTED' && (
                                            <>
                                                <button
                                                    className="action-btn grant"
                                                    onClick={() => onDecision(leave.id, 'GRANT')}
                                                >
                                                    ✅ Grant
                                                </button>
                                                <button
                                                    className="action-btn reject"
                                                    onClick={() => onDecision(leave.id, 'REJECT')}
                                                >
                                                    ❌ Reject
                                                </button>
                                            </>
                                        )}
                                    </td>
                                )}
                            </tr>
                        );
                    })}
                </tbody>
            </table>
        </div>
    );
}

export default LeaveTable;

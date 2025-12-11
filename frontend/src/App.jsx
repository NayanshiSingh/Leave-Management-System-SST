import { useState } from 'react';
import StudentDashboard from './pages/StudentDashboard';
import WardenDashboard from './pages/WardenDashboard';
import './App.css';

function App() {
  const [role, setRole] = useState('student');

  return (
    <div className="app">
      <nav className="role-switcher">
        <button
          className={`role-btn ${role === 'student' ? 'active' : ''}`}
          onClick={() => setRole('student')}
        >
          🎓 Student
        </button>
        <button
          className={`role-btn ${role === 'warden' ? 'active' : ''}`}
          onClick={() => setRole('warden')}
        >
          🛡️ Warden
        </button>
      </nav>

      {role === 'student' ? <StudentDashboard /> : <WardenDashboard />}
    </div>
  );
}

export default App;

import { useEffect, useState } from 'react';

function App() {
  const [reports, setReports] = useState([]);

  useEffect(() => {
    fetch('http://127.0.0.1:8000/api/reports/')
      .then((res) => res.json())
      .then((data) => setReports(data))
      .catch(() => setReports([]));
  }, []);

  return (
    <div style={{ fontFamily: 'sans-serif', padding: '24px' }}>
      <h1>RouteRada</h1>
      <p>Latest crowd reports from the community.</p>
      <ul>
        {reports.map((report) => (
          <li key={report.id}>
            <strong>{report.crowd_level}</strong>: {report.comment}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;

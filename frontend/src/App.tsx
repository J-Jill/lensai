import { useEffect, useState } from "react";

type Health = {
  status: string;
  database: string;
};

const API_URL = import.meta.env.VITE_API_URL;
if (!API_URL) {
  throw new Error(
    "Falta VITE_API_URL. Copia frontend/.env.example a frontend/.env.local",
  );
}
function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API_URL}/health`)
      .then((response) => response.json())
      .then((data: Health) => setHealth(data))
      .catch(() => setError("No se pudo conectar con el backend"));
  }, []);

  return (
    <main>
      <h1>LensAI</h1>
      {error && <p>{error}</p>}
      {!health && !error && <p>Comprobando…</p>}
      {health && (
        <ul>
          <li>API: {health.status}</li>
          <li>Base de datos: {health.database}</li>
        </ul>
      )}
    </main>
  );
}

export default App;

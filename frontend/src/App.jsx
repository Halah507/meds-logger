import { useEffect, useState } from "react";
import { API } from "./api";

export default function App() {
  const [meds, setMeds] = useState([]);
  const [name, setName] = useState("");
  const [strength, setStrength] = useState("");
  const [route, setRoute] = useState("");
  const [instructions, setInstructions] = useState("");

  const load = async () => {
    const { data } = await API.get("/meds");
    setMeds(data);
  };

  useEffect(() => { load(); }, []);

  const addMed = async (e) => {
    e.preventDefault();
    try{
      if (!name.trim()) { alert("Medication name is required"); return; }
      await API.post("/meds", { name, strength, route, instructions });
      setName(""); setStrength(""); setRoute(""); setInstructions("");
      await load();
    } catch(err){
      const msg = err?.response?.data?.error || err.message || "Unknown error";
      alert("Failed to add medication: " + msg);
      console.error(err);
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1 className="h1">Medications Logger</h1>
        <div className="subtle">Add your medications and keep track easily.</div>
      </header>

      <div className="card">
        <h2 className="section-title">Add a Medication</h2>
        <form className="form" onSubmit={addMed}>
          <input className="input" placeholder="Medication name *" required value={name} onChange={e=>setName(e.target.value)} />
          <div className="grid-2">
            <input className="input" placeholder="Strength (e.g., 500 mg)" value={strength} onChange={e=>setStrength(e.target.value)} />
            <input className="input" placeholder="Route (e.g., PO, IM)" value={route} onChange={e=>setRoute(e.target.value)} />
          </div>
          <textarea className="textarea" placeholder="Instructions (e.g., 1 tab BID after food)" value={instructions} onChange={e=>setInstructions(e.target.value)} />
          <div>
            <button className="btn" type="submit">Add Medication</button>
          </div>
        </form>
      </div>

      <div className="spacer"></div>

      <div className="card">
        <h2 className="section-title">My Medications</h2>
        <ul className="list">
          {meds.length === 0 && <li className="subtle">No medications yet.</li>}
          {meds.map(m => (
            <li key={m.id} className="list-item">
              <div>
                <strong>{m.name}</strong>
                <div className="kv">
                  {m.strength ? `${m.strength} · ` : ""}{m.route || ""}{(m.strength||m.route) ? " · " : ""}{m.instructions || "—"}
                </div>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}


from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
from models import SessionLocal, Medication, DoseLog, init_db

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})
init_db()

@app.get("/api/health")
def health():
    return {"ok": True, "service": "meds-logger", "time": datetime.utcnow().isoformat()}

# --- Minimal Medications CRUD (list + create for now) ---
@app.get("/api/meds")
def get_meds():
    db = SessionLocal()
    meds = db.query(Medication).order_by(Medication.created_at.desc()).all()
    out = [{
        "id": m.id, "name": m.name, "strength": m.strength,
        "route": m.route, "instructions": m.instructions,
        "created_at": m.created_at.isoformat()
    } for m in meds]
    db.close()
    return jsonify(out)

@app.post("/api/meds")
def create_med():
    data = request.get_json(force=True)
    if not data.get("name", "").strip():
        return jsonify({"error": "name is required"}), 400
    db = SessionLocal()
    m = Medication(
        name=data["name"].strip(),
        strength=data.get("strength"),
        route=data.get("route"),
        instructions=data.get("instructions"),
    )
    db.add(m); db.commit(); db.refresh(m)
    out = {"id": m.id, "name": m.name, "strength": m.strength, "route": m.route,
           "instructions": m.instructions, "created_at": m.created_at.isoformat()}
    db.close()
    return jsonify(out), 201

if __name__ == "__main__":
    app.run(debug=True, port=5001)

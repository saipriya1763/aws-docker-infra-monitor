import os, logging, psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, request, jsonify

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
app = Flask(__name__)
SIMULATE_CRASH = False

def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "infradb"),
        user=os.getenv("DB_USER", "infraadmin"),
        password=os.getenv("DB_PASSWORD", "SecurePass123!"),
        port=os.getenv("DB_PORT", "5432"),
        connect_timeout=3
    )

@app.route("/health")
def health():
    if SIMULATE_CRASH:
        logging.error("Health check failed: simulated crash active")
        return jsonify({"status": "unhealthy", "reason": "Simulated failure"}), 500
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        cur.close()
        conn.close()
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception as e:
        logging.error(f"Database connectivity failure: {e}")
        return jsonify({"status": "unhealthy", "database": "disconnected", "error": str(e)}), 503

@app.route("/simulate-failure", methods=["POST"])
def toggle_failure():
    global SIMULATE_CRASH
    SIMULATE_CRASH = not SIMULATE_CRASH
    logging.warning(f"SIMULATE_CRASH toggled to {SIMULATE_CRASH}")
    return jsonify({"simulate_crash": SIMULATE_CRASH}), 200

@app.route("/incidents", methods=["GET"])
def get_incidents():
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM incidents ORDER BY created_at DESC;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows), 200

@app.route("/incidents", methods=["POST"])
def create_incident():
    data = request.get_json() or {}
    if "service_name" not in data or "severity" not in data:
        return jsonify({"error": "service_name and severity are required"}), 400
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "INSERT INTO incidents (service_name, severity, status, description) VALUES (%s, %s, %s, %s) RETURNING *;",
        (data["service_name"], data["severity"], data.get("status", "OPEN"), data.get("description", ""))
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(row), 201

@app.route("/incidents/<int:incident_id>", methods=["PUT", "PATCH"])
def update_incident(incident_id):
    data = request.get_json() or {}
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE incidents SET status = COALESCE(%s, status), severity = COALESCE(%s, severity), description = COALESCE(%s, description) WHERE id = %s RETURNING *;",
        (data.get("status"), data.get("severity"), data.get("description"), incident_id)
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not row:
        return jsonify({"error": "Incident not found"}), 404
    return jsonify(row), 200

@app.route("/incidents/<int:incident_id>", methods=["DELETE"])
def delete_incident(incident_id):
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("DELETE FROM incidents WHERE id = %s RETURNING id;", (incident_id,))
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not row:
        return jsonify({"error": "Incident not found"}), 404
    return jsonify({"deleted_id": row["id"], "status": "deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
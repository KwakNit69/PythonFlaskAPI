from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(
        host="localhost", user="root", password="", database="event_system"
    )

@app.route('/events', methods=['GET', 'POST'])
def handle_events():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    if request.method == 'POST':
        data = request.get_json()
        # MySQL Auto-increment logic
        cursor.execute("SELECT eventID FROM events ORDER BY eventID DESC LIMIT 1")
        last = cursor.fetchone()
        last_num = int(last['eventID'].replace('E', '')) if last else 0
        new_id = f"E{str(last_num + 1).zfill(3)}"
        
        cursor.execute("INSERT INTO events (eventID, eventName, eventDate, eventVenue, slots) VALUES (%s, %s, %s, %s, %s)",
                       (new_id, data['eventName'], data['eventDate'], data['eventVenue'], data['slots']))
        db.commit()
        db.close()
        return jsonify({"eventID": new_id}), 201

    cursor.execute("SELECT * FROM events")
    res = cursor.fetchall()
    db.close()
    return jsonify(res)

@app.route('/events/deduct/<id>', methods=['POST'])
def deduct(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT slots FROM events WHERE eventID = %s", (id,))
    event = cursor.fetchone()
    
    if event and event['slots'] > 0:
        cursor.execute("UPDATE events SET slots = slots - 1 WHERE eventID = %s", (id,))
        db.commit()
        db.close()
        return jsonify({"success": True})
    
    db.close()
    return jsonify({"error": "No slots"}), 400

if __name__ == '__main__':
    app.run(port=5001, debug=True)
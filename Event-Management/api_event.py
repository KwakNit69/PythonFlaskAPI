from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(
        host="localhost", user="root", password="", database="event_system"
    )

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if data.get('username') == 'admin' and data.get('password') == 'password123':
        return jsonify({"success": True, "token": "admin-session-secure-99"}), 200
    return jsonify({"success": False, "message": "Invalid Credentials"}), 401

@app.route('/events', methods=['GET', 'POST'])
def handle_events():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    if request.method == 'POST':
        data = request.get_json()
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

@app.route('/events/<id>', methods=['DELETE'])
def delete_event(id):
    auth_token = request.headers.get('Authorization')
    if auth_token != "admin-session-secure-99":
        return jsonify({"error": "Unauthorized"}), 403
        
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM events WHERE eventID = %s", (id,))
    db.commit()
    db.close()
    return jsonify({"message": "Deleted"}), 200

if __name__ == '__main__':
    app.run(port=5001, debug=True)
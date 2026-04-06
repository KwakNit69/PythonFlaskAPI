from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(
        host="localhost", user="root", password="", database="event_system"
    )

@app.route('/tickets', methods=['GET', 'POST'])
def handle_tickets():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        data = request.get_json()
        target_event = data['eventID']
        
        cursor.execute("SELECT slots, eventName FROM events WHERE eventID = %s", (target_event,))
        event = cursor.fetchone()
        
        if not event or event['slots'] <= 0:
            db.close()
            return jsonify({"error": "Event Full or Not Found"}), 400

        cursor.execute("SELECT COUNT(*) as total FROM tickets WHERE eventID = %s", (target_event,))
        next_num = cursor.fetchone()['total'] + 1
        t_id = f"{target_event}-T{str(next_num).zfill(3)}"

        try:
            cursor.execute("UPDATE events SET slots = slots - 1 WHERE eventID = %s", (target_event,))
            cursor.execute("INSERT INTO tickets (ticketID, eventID, buyerName, status) VALUES (%s, %s, %s, %s)",
                           (t_id, target_event, data['buyerName'], 'PAID'))
            db.commit()
            db.close()
            return jsonify({"message": "Success!", "ticketID": t_id}), 201
        except Exception as e:
            db.rollback()
            db.close()
            return jsonify({"error": str(e)}), 500

    cursor.execute("SELECT * FROM tickets")
    res = cursor.fetchall()
    db.close()
    return jsonify(res)

@app.route('/tickets/get_active_events', methods=['GET'])
def get_events_for_tickets():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT eventID, eventName, slots FROM events")
    res = cursor.fetchall()
    db.close()
    return jsonify(res)

if __name__ == '__main__':
    app.run(port=5002, debug=True)
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# Database connection helper
def get_db():
    return mysql.connector.connect(
        host="localhost", 
        user="root", 
        password="", 
        database="event_system"
    )

@app.route('/tickets', methods=['GET', 'POST'])
def handle_tickets():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        data = request.get_json()
        target_event = data['eventID']
        
        # 1. Check if Event exists and has slots
        cursor.execute("SELECT slots, eventName FROM events WHERE eventID = %s", (target_event,))
        event = cursor.fetchone()
        
        if not event:
            db.close()
            return jsonify({"error": "Event not found"}), 404
        
        if event['slots'] <= 0:
            db.close()
            return jsonify({"error": f"Sold out! {event['eventName']} has no slots left."}), 400

        # 2. GENERATE TICKET ID (EVENT SPECIFIC)
        # Count how many tickets already exist for THIS specific event
        cursor.execute("SELECT COUNT(*) as total FROM tickets WHERE eventID = %s", (target_event,))
        count_data = cursor.fetchone()
        next_num = count_data['total'] + 1
        
        # Format: E001-T001, E001-T002, etc.
        t_id = f"{target_event}-T{str(next_num).zfill(3)}"

        # 3. THE TRANSACTION
        try:
            # Deduct the slot
            cursor.execute("UPDATE events SET slots = slots - 1 WHERE eventID = %s", (target_event,))
            
            # Insert the ticket with the NEW ID format
            sql = "INSERT INTO tickets (ticketID, eventID, buyerName, status) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (t_id, target_event, data['buyerName'], 'PAID'))
            
            db.commit()
            db.close()
            return jsonify({"message": "Success!", "ticketID": t_id, "event": event['eventName']}), 201
        except Exception as e:
            db.rollback()
            db.close()
            return jsonify({"error": "Database error: " + str(e)}), 500

    # GET Method: Fetch all tickets
    cursor.execute("SELECT * FROM tickets")
    res = cursor.fetchall()
    db.close()
    return jsonify(res)


@app.route('/tickets/get_active_events', methods=['GET'])
def get_events_for_tickets():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    # Fetch events directly from the database
    cursor.execute("SELECT eventID, eventName, slots FROM events")
    res = cursor.fetchall()
    db.close()
    return jsonify(res)

if __name__ == '__main__':
    app.run(port=5002, debug=True)
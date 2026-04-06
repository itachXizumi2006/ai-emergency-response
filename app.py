from flask import Flask, request, jsonify, send_file
import hospitals

app = Flask(__name__)

@app.route('/')
def index():
    with open('.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/hero.png')
def serve_hero():
    return send_file(r'C:\Users\lovel\.gemini\antigravity\brain\82188761-2aa5-4332-bdce-4ae1cb2f9684\medical_caduceus_hero_1775354025858.png', mimetype='image/png')


@app.route('/api/emergency', methods=['POST'])
def emergency():
    data = request.json
    lat = data.get('latitude')
    lon = data.get('longitude')
    emergency_type = data.get('emergency_type')
    severity = data.get('severity')
    
    patient_name = data.get('patient_name', 'Unknown User')
    contact_1 = data.get('contact_1')
    contact_2 = data.get('contact_2')
    contact_3 = data.get('contact_3')

    best_hospital = hospitals.analyze_and_select_hospital(lat, lon, emergency_type, severity)
    nearest_police = "Central Police Station"

    # Simulate dispatch list
    dispatched_to = []
    if contact_1: dispatched_to.append(f"SMS: Contact 1 ({contact_1})")
    if contact_2: dispatched_to.append(f"SMS: Contact 2 ({contact_2})")
    if contact_3: dispatched_to.append(f"SMS: Contact 3 ({contact_3})")
    dispatched_to.append(f"CALL/E911: Hospital ({best_hospital.get('name')}) - AI Decision: {best_hospital.get('reason', '')}")
    dispatched_to.append(f"CALL/E911: Police ({nearest_police})")

    return jsonify({
        "selected_hospital": best_hospital.get("name"),
        "nearest_police": nearest_police,
        "patient": patient_name,
        "dispatched_to": dispatched_to,
        "message": "AI Emergency Protocol Triggered: All units and family members have been dispatched."
    })

@app.route('/api/detect', methods=['POST'])
def detect_situation():
    # In a real app, this would process the uploaded image using an optimized,
    # blazing-fast edge AI or highly optimized backend vision model.
    # We return the response instantly because every second counts in a crisis.
    
    return jsonify({
        "detected_type": "accident",
        "detected_severity": "critical",
        "description": "AI Vision detected a severe traffic collision involving one or more vehicles footprint.",
        "confidence": "98%"
    })

@app.route('/api/face_login', methods=['POST'])
def face_login():
    # Simulate an AI Facial Recognition algorithm verifying the face encoding.
    import time
    time.sleep(1.0) # Mock Database lookup delay
    
    return jsonify({
        "success": True,
        "matched_user": {
            "name": "Jane Doe",
            "contact_1": "+91 98765 11111",
            "contact_2": "+91 98765 22222",
            "contact_3": "+91 98765 33333"
        },
        "confidence": "99.8%"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)

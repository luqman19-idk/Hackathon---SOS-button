from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/sos-alert', methods=['POST'])
def sos_alert():
    data = request.json
    lat = data.get('lat')
    lon = data.get('lon')
    if lat is None or lon is None:
        return jsonify({'error': 'Missing location data'}), 400

    # Here you can log, notify police, or save to database
    print(f"SOS ALERT! Location: Latitude = {lat}, Longitude = {lon}")

    return jsonify({'message': 'SOS alert received'}), 200

@app.route('/')
def index():
    return "Flask backend running!"

if __name__ == '__main__':
    app.run(debug=True)

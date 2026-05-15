from flask import Flask, jsonify
import os
import time
import random

app = Flask(__name__)

# Configuration
CITY = os.environ.get('CITY', 'London')

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'weather'})

@app.route('/weather')
def get_weather():
    # Simulate API latency
    time.sleep(random.uniform(0.05, 0.2))
    
    weather_data = {
        'city': CITY,
        'temperature': random.randint(15, 30),
        'humidity': random.randint(40, 80),
        'condition': random.choice(['Sunny', 'Cloudy', 'Rainy']),
        'timestamp': time.time()
    }
    return jsonify(weather_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
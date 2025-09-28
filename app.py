import os
from flask import Flask, jsonify
from flask_cors import CORS
from keep_alive import keep_alive
import atexit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
CORS(app)

# Health check endpoint for keep-alive
@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'message': 'Application is running',
        'timestamp': str(os.environ.get('RENDER_EXTERNAL_URL', 'localhost'))
    })

@app.route('/')
def home():
    return jsonify({
        'message': 'Lucifer Tools API is running!',
        'status': 'active',
        'keep_alive': 'enabled'
    })

# Start keep-alive service
keep_alive.start()

# Stop keep-alive service on exit
atexit.register(keep_alive.stop)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)


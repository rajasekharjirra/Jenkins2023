from flask import Flask, jsonify, request
import os
from datetime import datetime

app = Flask(__name__)

# Configuration
app.config['JSON_SORT_KEYS'] = False
VERSION = "1.0.0"
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')

# ============= Math Utility Functions =============

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# ============= Flask Routes =============

@app.route('/', methods=['GET'])
def home():
    """Home endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Welcome to Jenkins2023 CI/CD Application',
        'version': VERSION,
        'environment': ENVIRONMENT,
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Jenkins2023',
        'version': VERSION,
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/api/version', methods=['GET'])
def get_version():
    """Get application version"""
    return jsonify({
        'version': VERSION,
        'environment': ENVIRONMENT
    }), 200

@app.route('/api/info', methods=['GET'])
def get_info():
    """Get application info"""
    return jsonify({
        'app_name': 'Jenkins2023',
        'version': VERSION,
        'environment': ENVIRONMENT,
        'environment_vars': {
            'ENVIRONMENT': ENVIRONMENT
        }
    }), 200

@app.route('/api/add', methods=['POST'])
def api_add():
    """Add two numbers via API"""
    data = request.get_json()
    try:
        a = data['a']
        b = data['b']
        result = add(a, b)
        return jsonify({
            'status': 'success',
            'operation': 'add',
            'a': a,
            'b': b,
            'result': result
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

@app.route('/api/subtract', methods=['POST'])
def api_subtract():
    """Subtract two numbers via API"""
    data = request.get_json()
    try:
        a = data['a']
        b = data['b']
        result = subtract(a, b)
        return jsonify({
            'status': 'success',
            'operation': 'subtract',
            'a': a,
            'b': b,
            'result': result
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

@app.route('/api/multiply', methods=['POST'])
def api_multiply():
    """Multiply two numbers via API"""
    data = request.get_json()
    try:
        a = data['a']
        b = data['b']
        result = multiply(a, b)
        return jsonify({
            'status': 'success',
            'operation': 'multiply',
            'a': a,
            'b': b,
            'result': result
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

@app.route('/api/divide', methods=['POST'])
def api_divide():
    """Divide two numbers via API"""
    data = request.get_json()
    try:
        a = data['a']
        b = data['b']
        result = divide(a, b)
        return jsonify({
            'status': 'success',
            'operation': 'divide',
            'a': a,
            'b': b,
            'result': result
        }), 200
    except ValueError as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

# ============= Error Handlers =============

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False') == 'True'
    app.run(host='0.0.0.0', port=port, debug=debug)

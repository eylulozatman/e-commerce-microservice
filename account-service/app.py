
import sys
import os

# Backend dizinini Python path'ine ekle
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from flask import Flask, send_from_directory
from flask_cors import CORS
from backend.controllers.account_controller import account_bp

# Flask uygulamasını oluştur
app = Flask(__name__, 
            static_url_path='/static',
            static_folder='frontend')
CORS(app)

# Blueprint'leri kaydet
app.register_blueprint(account_bp)

# Ana sayfalar
@app.route('/')
def home():
    return send_from_directory(app.static_folder, 'login.html')

@app.route('/login')
def login_page():
    return send_from_directory(app.static_folder, 'login.html')

@app.route('/register')
def register_page():
    return send_from_directory(app.static_folder, 'register.html')

# Static dosyalar
@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 ACCOUNT SERVICE - PORT 5001")
    print("=" * 50)
    print("📄 Login:    http://localhost:5001/login")
    print("📄 Register: http://localhost:5001/register")
    print("🔗 API:      http://localhost:5001/api/health")
    print("👤 Test:     eylul@example.com / 123")
    print("=" * 50)
    
    app.run(debug=True, port=5001, host='0.0.0.0')

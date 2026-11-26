# backend/app.py - initialize app and register blueprints
from flask import Flask
from flask_cors import CORS
import os

# optional: import db to initialize connection when available
try:
    from db import db as mongo_db  # noqa: F401
except Exception:
    mongo_db = None


app = Flask(__name__)

# Set secret key for sessions
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')

CORS(app, origins=["http://localhost:5173"], supports_credentials=True)


from api.routes import api_bp
from api.auth_routes import auth_bp
from api.certificate_routes import certificate_bp

app.register_blueprint(api_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(certificate_bp, url_prefix='/api/certificates')

if __name__ == '__main__':
    mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
    print(f"Starting backend on http://localhost:5000 — MONGO_URI={mongo_uri}")
    app.run(port=5000, debug=True, threaded=True)
# from api.auth_routes import auth_bp
from api.routes import api_bp
# from api.certificate_routes import certificate_bp
from flask import Flask
# from pymongo import MongoClient
from flask_cors import CORS
import os

app = Flask(__name__)

# Set secret key for sessions
app.secret_key = os.getenv(
    'SECRET_KEY', 'your-secret-key-change-in-production')

# client = MongoClient(
#     "mongodb+srv://rahulpedapudi01:Q6KC8S2yOvebW7ko@net-wise.x65vbp9.mongodb.net/")

# db = client["netwise"]
# collection = db["netwise-db"]

CORS(app, origins=["http://localhost:5173"], supports_credentials=True)


app.register_blueprint(api_bp, url_prefix='/api')
# app.register_blueprint(auth_bp, url_prefix='/api/auth')
# app.register_blueprint(certificate_bp, url_prefix='/api/certificates')

if __name__ == '__main__':
    app.run(port=5000, debug=True, threaded=True)

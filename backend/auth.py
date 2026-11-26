# import hashlib
# import secrets
# import string
# from datetime import datetime, timedelta
# from functools import wraps
# from flask import request, jsonify, session, g
# from pymongo import MongoClient
# from bson import ObjectId
# import os

# # MongoDB connection
# client = MongoClient(
#     "mongodb+srv://rahulpedapudi01:Q6KC8S2yOvebW7ko@net-wise.x65vbp9.mongodb.net/")
# db = client["netwise"]
# users_collection = db["users-db"]

# # Session configuration
# SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')


# def hash_password(password):
#     """Hash a password using SHA-256"""
#     return hashlib.sha256(password.encode()).hexdigest()


# def generate_session_token():
#     """Generate a random session token"""
#     return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))


# def register_user(username, password, email=None):
#     """Register a new user"""
#     # Check if username already exists
#     if users_collection.find_one({"username": username}):
#         return {"success": False, "message": "Username already exists"}

#     # Check if email already exists (if provided)
import hashlib
import secrets
import string
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify, g
from bson import ObjectId
import os

try:
	from db import db as mongo_db
except Exception:
	mongo_db = None


# Simple helpers — NOT production-ready
def hash_password(password: str) -> str:
	return hashlib.sha256(password.encode()).hexdigest()


def generate_session_token() -> str:
	return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))


def register_user(username, password, email=None):
	if mongo_db is None:
		return {"success": False, "message": "No database available"}

	users = mongo_db.users
	if users.find_one({"username": username}):
		return {"success": False, "message": "Username already exists"}

	if email and users.find_one({"email": email}):
		return {"success": False, "message": "Email already exists"}

	user = {
		"username": username,
		"password": hash_password(password),
		"email": email,
		"created_at": datetime.utcnow(),
		"last_login": None
	}

	result = users.insert_one(user)
	return {"success": True, "message": "User registered successfully", "user_id": str(result.inserted_id)}


def login_user(username, password):
	if mongo_db is None:
		return {"success": False, "message": "No database available"}

	users = mongo_db.users
	user = users.find_one({"username": username})
	if not user or user.get("password") != hash_password(password):
		return {"success": False, "message": "Invalid username or password"}

	session_token = generate_session_token()
	users.update_one({"_id": user["_id"]}, {"$set": {"last_login": datetime.utcnow()}})

	sessions = mongo_db.sessions
	session_data = {
		"user_id": str(user["_id"]),
		"username": user["username"],
		"token": session_token,
		"created_at": datetime.utcnow(),
		"expires_at": datetime.utcnow() + timedelta(hours=24),
	}
	sessions.insert_one(session_data)

	return {
		"success": True,
		"message": "Login successful",
		"session_token": session_token,
		"user": {"id": str(user["_id"]), "username": user["username"], "email": user.get("email")},
	}


def verify_session(session_token):
	if not session_token or mongo_db is None:
		return None

	sessions = mongo_db.sessions
	session_data = sessions.find_one({"token": session_token})
	if not session_data:
		return None

	if session_data.get("expires_at") and session_data["expires_at"] < datetime.utcnow():
		return None

	users = mongo_db.users
	try:
		user = users.find_one({"_id": ObjectId(session_data["user_id"])})
		if not user:
			return None
		return {"user_id": str(user["_id"]), "username": user["username"], "email": user.get("email")}
	except Exception:
		return None


def logout_user(session_token):
	if not session_token or mongo_db is None:
		return {"success": False, "message": "No session or DB"}
	sessions = mongo_db.sessions
	sessions.delete_one({"token": session_token})
	return {"success": True, "message": "Logout successful"}


def require_auth(f):
	@wraps(f)
	def decorated_function(*args, **kwargs):
		session_token = request.headers.get('Authorization', '').replace('Bearer ', '')
		if not session_token:
			session_token = request.cookies.get('session_token')

		user = verify_session(session_token)
		if not user:
			return jsonify({"error": "Authentication required"}), 401

		g.user = user
		return f(*args, **kwargs)

	return decorated_function


def optional_auth(f):
	@wraps(f)
	def decorated_function(*args, **kwargs):
		session_token = request.headers.get('Authorization', '').replace('Bearer ', '')
		if not session_token:
			session_token = request.cookies.get('session_token')

		user = verify_session(session_token)
		g.user = user
		return f(*args, **kwargs)

	return decorated_function

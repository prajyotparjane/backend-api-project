from flask import Blueprint, request, jsonify
from models.user_model import get_all_users, add_user
from app import mysql

user_bp = Blueprint("user_bp", __name__)

@user_bp.route("/", methods=["GET"])
def fetch_users():
    users = get_all_users(mysql)
    return jsonify(users)

@user_bp.route("/add", methods=["POST"])
def create_user():
    data = request.get_json()
    name = data["name"]
    email = data["email"]

    add_user(mysql, name, email)
    return jsonify({"message": "User added successfully"})
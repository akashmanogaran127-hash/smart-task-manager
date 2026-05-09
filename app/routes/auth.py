from flask import Blueprint, request, jsonify, render_template
from app import db
from app.models.user import User

auth_bp = Blueprint("auth", __name__)



@auth_bp.route("/register", methods=["GET"])
def register_page():
    return render_template("register.html")



@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    
    existing_user = User.query.filter_by(username=username).first()

    if existing_user:
        return jsonify({"message": "User already exists"}), 400

    
    user = User(username=username, password=password)

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"})



@auth_bp.route("/login", methods=["GET"])
def login_page():
    return render_template("login.html")



@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username, password=password).first()

    if user:
        return jsonify({
            "message": "Login success",
            "user_id": user.id
        })

    return jsonify({"message": "Invalid credentials"}), 401
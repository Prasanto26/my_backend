from flask import Blueprint, jsonify, request

user_bp = Blueprint("users", __name__, url_prefix="/api/users")

user_service = None

def init_controller(service):
    global user_service
    user_service = service

@user_bp.route("/", methods=["GET"])
def get_users():
    try:
        users = user_service.fetch_all_users()
        return jsonify({"success": True, "data": users}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@user_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    try:
        user = user_service.fetch_user(user_id)
        if not user:
            return jsonify({"success": False, "error": "User not found"}), 404
        return jsonify({"success": True, "data": user}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@user_bp.route("/", methods=["POST"])
def create_user():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "No JSON body provided"}), 400
        result = user_service.add_user(data)
        return jsonify({"success": True, "data": result}), 201
    except ValueError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@user_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "No JSON body provided"}), 400
        result = user_service.update_user(user_id, data)
        return jsonify({"success": True, "data": result}), 200
    except ValueError as ve:
        return jsonify({"success": False, "error": str(ve)}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@user_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    try:
        result = user_service.remove_user(user_id)
        return jsonify({"success": True, "data": result}), 200
    except ValueError as ve:
        return jsonify({"success": False, "error": str(ve)}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500 

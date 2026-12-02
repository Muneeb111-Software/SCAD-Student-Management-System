
from flask import Blueprint, jsonify, request
from services.processing_service import process_tasks

processing_bp = Blueprint("processing", __name__)


@processing_bp.route("/process", methods=["GET"])
def process():
    """Run background processing jobs using the selected mode."""

    mode = request.args.get("mode", "").lower()

    if mode not in ["sequential", "threading", "asyncio"]:
        return jsonify({
            "error": "Invalid mode. Choose sequential, threading, or asyncio."
        }), 400

    try:
        result = process_tasks(mode)
        return jsonify(result), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

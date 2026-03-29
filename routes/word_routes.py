from flask import Blueprint, jsonify, request
from services.word_service import WordService

word_bp = Blueprint("words", __name__)
service = WordService()

@word_bp.route("/words", methods=["GET"])
def get_words():
    return jsonify(service.get_all())

@word_bp.route("/random", methods=["GET"])
def random_word():
    word = service.get_random()
    if not word:
        return jsonify({"error": "Không tìm thấy từ nào"}), 404
    return jsonify(word)

@word_bp.route("/search", methods=["GET"])
def search_word():
    keyword = request.args.get("q", "").strip()
    if not keyword:
        return jsonify({"error": "Thiếu tham số 'q'"}), 400
    return jsonify(service.search(keyword))
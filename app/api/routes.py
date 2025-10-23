from flask import jsonify
from . import api

@api.route('/health')
def health():
    return jsonify(status='ok')
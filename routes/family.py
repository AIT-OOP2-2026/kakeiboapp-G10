
from flask import Blueprint, jsonify
from aggregations.family import get_monthly_spending

family_bp = Blueprint("family", __name__)

@family_bp.route("/api/monthly-spending")
def monthly_spending():
    data = get_monthly_spending()
    return jsonify(data)

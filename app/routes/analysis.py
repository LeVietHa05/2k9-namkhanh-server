from flask import Blueprint, request, jsonify
from ..models import Device, Measurement, Analysis, db
from sqlalchemy import desc
from datetime import datetime

bp = Blueprint('analysis', __name__)


@bp.route('', methods=['GET'])
def get_analysis():
    return "working in progress"

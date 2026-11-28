import os
import re
import math

from datetime import datetime, timezone
from collections import Counter
from flask import Flask, request, jsonify, render_template
from firebase_config import get_db
from firebase_admin import firestore

app = Flask(__name__)

RES = ('products', 'customers', 'orders')


def now():
    return datetime.now(timezone.utc).isoformat()


class Invalid(Exception):
    pass


class Missing(Exception):
    pass


@app.errorhandler(Invalid)
def bad(e):
    return jsonify(error=str(e)), 400


@app.errorhandler(Missing)
def missing(e):
    return jsonify(error=str(e)), 404


@app.errorhandler(Exception)
def fail(e):
    from werkzeug.exceptions import HTTPException

    if isinstance(e, HTTPException):
        return jsonify(error=e.description), e.code

    app.logger.exception('Request failed')

    return jsonify(
        error='Database operation failed. Check credentials and server logs.'
    ), 503

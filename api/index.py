"""
Vercel Serverless Flask App
============================
This is the SAME Flask app as app.py, but adapted for Vercel:
  - No app.run() — Vercel manages the server
  - Connections use ENVIRONMENT VARIABLES (not hardcoded localhost)
  - Routes start with /api/ (Vercel convention)
  - The variable MUST be named 'app' — Vercel looks for this name
"""

from flask import Flask, request, jsonify, Response
from datetime import datetime
import json
import os

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Project 1 Routes — Basic endpoints (no database yet)
# ---------------------------------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/api/webhook-test", methods=["POST"])
def webhook_test():
    data = request.get_json(force=True, silent=True) or {}
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # In serverless, print() goes to Vercel Logs (not a terminal)
    print(f"[{timestamp}] Webhook received: {data}")
    return jsonify({"received": True, "echo": data})

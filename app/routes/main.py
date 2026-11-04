"""Dashboard and technical endpoints."""

from __future__ import annotations

from flask import Blueprint, current_app, jsonify, redirect, render_template, url_for

from ..services import analytics

bp = Blueprint("main", __name__)


@bp.route("/")
def dashboard():
    return render_template("dashboard.html", stats=analytics.dashboard(), active="dashboard")


@bp.route("/favicon.ico")
def favicon():
    """Browsers ask for /favicon.ico on error pages: redirect to the SVG icon."""
    return redirect(url_for("static", filename="img/favicon.svg"), code=302)


@bp.route("/health")
def health():
    return jsonify(
        status="ok",
        application=current_app.config["APP_NAME"],
        version=current_app.config["APP_VERSION"],
    )

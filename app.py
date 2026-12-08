"""
Agro Link - Geo-Aware Direct Farmer to Consumer Supply Chain
--------------------------------------------------------------
A Flask web app connecting farmers directly to consumers.
Farmers list crops (Rice, Paddy, Jowar, Cotton, Dal, Wheat, Maize).
Consumers browse by crop, view listings, and "buy" to reveal the
farmer's contact number to arrange purchase directly (no middlemen).
"""

import os
import re
from datetime import datetime, timezone
from urllib.parse import urlparse

from flask import Flask, render_template, redirect, url_for, request, flash, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager, UserMixin, login_user, login_required,
    logout_user, current_user
)
from sqlalchemy import func
from werkzeug.security import generate_password_hash, check_password_hash

from district_data import (
    CROP_LIST, get_states, get_districts, get_district_info, is_valid_location
)

# ---------------------------------------------------------------------------
# App & DB setup
# ---------------------------------------------------------------------------
app = Flask(__name__)
# Set SECRET_KEY in your environment for any real deployment.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "agro-link-dev-secret-change-in-production")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///agro_link.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to continue."
login_manager.login_message_category = "info"

PHONE_RE = re.compile(r"^\d{10}$")
MIN_PASSWORD_LENGTH = 6


def utcnow():
    """Timezone-aware 'now' (datetime.utcnow() is deprecated)."""
    return datetime.now(timezone.utc)


def is_safe_redirect(target):
    """Allow only same-site relative paths in ?next= (prevents open redirects)."""
    if not target:
        return False
    parts = urlparse(target)
    return not parts.scheme and not parts.netloc and target.startswith("/") and not target.startswith("//")


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'farmer' or 'consumer'
    state = db.Column(db.String(80))
    district = db.Column(db.String(80))
    password_hash = db.Column(db.String(255), nullable=False)

    listings = db.relationship("CropListing", backref="farmer", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class CropListing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    crop_name = db.Column(db.String(50), nullable=False)
    area_acres = db.Column(db.Float, nullable=False)
    is_organic = db.Column(db.Boolean, default=False)
    quantity_kg = db.Column(db.Float, nullable=False)
    price_per_kg = db.Column(db.Float, nullable=False)
    state = db.Column(db.String(80), nullable=False)
    district = db.Column(db.String(80), nullable=False)
    date_added = db.Column(db.DateTime, default=utcnow)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Create database tables for production servers such as Gunicorn too.
with app.app_context():
    db.create_all()


# ---------------------------------------------------------------------------
# Routes - Public
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    # One grouped query for all crop counts (instead of one query per crop)
    rows = (
        db.session.query(CropListing.crop_name, func.count(CropListing.id))
        .group_by(CropListing.crop_name)
        .all()
    )
    counts = dict(rows)
    crop_counts = {crop: counts.get(crop, 0) for crop in CROP_LIST}

    return render_template(
        "index.html",
        crop_list=CROP_LIST,
        crop_counts=crop_counts,
        states=get_states(),
    )


@app.route("/district-info")
def district_info():
    state = request.args.get("state", "")
    district = request.args.get("district", "")

    districts = get_districts(state) if state else []

    # If the state was just changed, the old district no longer belongs to it.
    # Reset it so the page asks the user to pick a district again.
    if district not in districts:
        district = ""

    info = get_district_info(state, district) if (state and district) else None
    return render_template(
        "district_info.html",
        states=get_states(),
        districts=districts,
        selected_state=state if districts else "",
        selected_district=district,
        info=info,
    )


@app.route("/crop/<crop_name>")
def crop_listings(crop_name):
    if crop_name not in CROP_LIST:
        abort(404)
    listings = (
        CropListing.query.filter_by(crop_name=crop_name)
        .order_by(CropListing.date_added.desc())
        .all()
    )
    return render_template("crop_listings.html", crop_name=crop_name, listings=listings)


@app.route("/listing/<int:listing_id>")
@login_required
def listing_detail(listing_id):
    listing = db.session.get(CropListing, listing_id)
    if not listing:
        abort(404)
    return render_template("listing_detail.html", listing=listing, revealed=False)


@app.route("/listing/<int:listing_id>/contact", methods=["POST"])
@login_required
def reveal_contact(listing_id):
    """'Buy Now' - the farmer's phone number is only sent to the browser
    after a consumer explicitly requests it (it is NOT in the page source before)."""
    listing = db.session.get(CropListing, listing_id)
    if not listing:
        abort(404)
    if current_user.role != "consumer":
        abort(403)
    return render_template("listing_detail.html", listing=listing, revealed=True)


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        role = request.form.get("role", "")
        state = request.form.get("state", "").strip()
        district = request.form.get("district", "").strip()
        password = request.form.get("password", "")

        errors = []
        if not (name and phone and role and password):
            errors.append("Please fill in all required fields.")
        else:
            if role not in ("farmer", "consumer"):
                errors.append("Invalid role selected.")
            if not PHONE_RE.match(phone):
                errors.append("Phone number must be exactly 10 digits.")
            if len(password) < MIN_PASSWORD_LENGTH:
                errors.append(f"Password must be at least {MIN_PASSWORD_LENGTH} characters.")
            if state and not get_districts(state):
                errors.append("Please choose a valid state.")
            elif district and not is_valid_location(state, district):
                errors.append("Please choose a district that belongs to the selected state.")
            if not errors and User.query.filter_by(phone=phone).first():
                errors.append("An account with this phone number already exists.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return redirect(url_for("register"))

        user = User(name=name, phone=phone, role=role, state=state or None, district=district or None)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html", states=get_states())


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(phone=phone).first()

        if user and user.check_password(password):
            login_user(user)
            flash(f"Welcome back, {user.name}!", "success")
            next_page = request.args.get("next")
            if is_safe_redirect(next_page):
                return redirect(next_page)
            return redirect(url_for("dashboard"))

        flash("Invalid phone number or password.", "danger")
        # Keep ?next= so the redirect still works after a failed attempt
        return redirect(url_for("login", next=request.args.get("next")) if request.args.get("next") else url_for("login"))

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# Dashboard (farmers add crops / consumers see their activity)
# ---------------------------------------------------------------------------
@app.route("/dashboard")
@login_required
def dashboard():
    my_listings = []
    if current_user.role == "farmer":
        my_listings = (
            CropListing.query.filter_by(farmer_id=current_user.id)
            .order_by(CropListing.date_added.desc())
            .all()
        )
    return render_template("dashboard.html", my_listings=my_listings)


@app.route("/add-crop", methods=["GET", "POST"])
@login_required
def add_crop():
    if current_user.role != "farmer":
        flash("Only farmer accounts can add crop listings.", "danger")
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        crop_name = request.form.get("crop_name", "")
        area_acres = request.form.get("area_acres", "")
        quantity_kg = request.form.get("quantity_kg", "")
        price_per_kg = request.form.get("price_per_kg", "")
        is_organic = request.form.get("is_organic") == "on"
        state = request.form.get("state", "")
        district = request.form.get("district", "")

        errors = []
        if crop_name not in CROP_LIST:
            errors.append("Please choose a valid crop.")
        try:
            area_acres = float(area_acres)
            quantity_kg = float(quantity_kg)
            price_per_kg = float(price_per_kg)
            # `not x > 0` also rejects NaN, which `x <= 0` would let through
            if not (area_acres > 0 and quantity_kg > 0 and price_per_kg > 0):
                errors.append("Area, quantity and price must be positive numbers.")
        except ValueError:
            errors.append("Area, quantity and price must be valid numbers.")
        if not (state and district):
            errors.append("Please select state and district.")
        elif not is_valid_location(state, district):
            errors.append("Selected district does not belong to the selected state.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return redirect(url_for("add_crop"))

        listing = CropListing(
            farmer_id=current_user.id,
            crop_name=crop_name,
            area_acres=area_acres,
            is_organic=is_organic,
            quantity_kg=quantity_kg,
            price_per_kg=price_per_kg,
            state=state,
            district=district,
        )
        db.session.add(listing)
        db.session.commit()
        flash("Crop listing added successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_crop.html", crop_list=CROP_LIST, states=get_states())


@app.route("/delete-crop/<int:listing_id>", methods=["POST"])
@login_required
def delete_crop(listing_id):
    listing = db.session.get(CropListing, listing_id)
    if not listing:
        abort(404)
    if listing.farmer_id != current_user.id:
        abort(403)
    db.session.delete(listing)
    db.session.commit()
    flash("Listing removed.", "info")
    return redirect(url_for("dashboard"))


# ---------------------------------------------------------------------------
# API helper: districts for a given state (used by JS to populate dropdown)
# ---------------------------------------------------------------------------
@app.route("/api/districts")
def api_districts():
    state = request.args.get("state", "")
    return {"districts": get_districts(state)}


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(403)
def forbidden(e):
    return render_template("403.html"), 403


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Debug mode is for local development only. Set FLASK_DEBUG=0 to turn it off.
    app.run(debug=os.environ.get("FLASK_DEBUG", "1") == "1")

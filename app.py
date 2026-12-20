from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from prometheus_flask_exporter import PrometheusMetrics
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///foodbridge.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
metrics = PrometheusMetrics(app)

class Donation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    donor = db.Column(db.String(100), nullable=False)
    food = db.Column(db.String(150), nullable=False)
    meals = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(250), nullable=False)
    deadline = db.Column(db.String(50), nullable=False)
    ngo = db.Column(db.String(100), default="")
    status = db.Column(db.String(30), default="Available")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/")
def home():
    total = Donation.query.count()
    available = Donation.query.filter_by(status="Available").count()
    completed = Donation.query.filter_by(status="Completed").all()
    meals = sum(d.meals for d in completed)

    return render_template(
        "index.html",
        total=total,
        available=available,
        completed=len(completed),
        meals=meals
    )

@app.route("/donate", methods=["GET", "POST"])
def donate():
    if request.method == "POST":
        donation = Donation(
            donor=request.form["donor"],
            food=request.form["food"],
            meals=int(request.form["meals"]),
            location=request.form["location"],
            deadline=request.form["deadline"]
        )
        db.session.add(donation)
        db.session.commit()
        return redirect(url_for("donations"))

    return render_template("donate.html")

@app.route("/donations")
def donations():
    items = Donation.query.order_by(Donation.id.desc()).all()
    return render_template("donations.html", items=items)

@app.route("/accept/<int:id>", methods=["POST"])
def accept(id):
    donation = db.get_or_404(Donation, id)

    if donation.status == "Available":
        donation.ngo = request.form["ngo"]
        donation.status = "Accepted"
        db.session.commit()

    return redirect(url_for("donations"))

@app.route("/complete/<int:id>", methods=["POST"])
def complete(id):
    donation = db.get_or_404(Donation, id)

    if donation.status == "Accepted":
        donation.status = "Completed"
        db.session.commit()

    return redirect(url_for("admin"))

@app.route("/admin")
def admin():
    items = Donation.query.order_by(Donation.id.desc()).all()
    return render_template("admin.html", items=items)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session, abort
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from assistant import answer_question

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-development-secret")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///portfolio.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(80), default="Web Development")
    description = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.String(250), default="")
    github_url = db.Column(db.String(300), default="")
    live_url = db.Column(db.String(300), default="")
    featured = db.Column(db.Boolean, default=False)

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    category = db.Column(db.String(80), default="Technical")
    proficiency = db.Column(db.Integer, default=70)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    subject = db.Column(db.String(180), default="")
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

def admin_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if not session.get("admin_id"):
            return redirect(url_for("admin_login", next=request.path))
        return fn(*args, **kwargs)
    return wrapped

@app.context_processor
def inject_profile():
    return {"profile": {
        "name": os.getenv("PORTFOLIO_NAME", "Your Name"),
        "role": os.getenv("PORTFOLIO_ROLE", "B.Tech AIML Student & Developer"),
        "tagline": os.getenv("PORTFOLIO_TAGLINE", "Building useful digital experiences with code and intelligence."),
        "email": os.getenv("PORTFOLIO_EMAIL", "hello@example.com")
    }}

@app.route("/")
def index():
    projects = Project.query.order_by(Project.featured.desc(), Project.id.desc()).all()
    skills = Skill.query.order_by(Skill.category, Skill.name).all()
    return render_template("index.html", projects=projects, skills=skills)

@app.post("/contact")
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    body = request.form.get("message", "").strip()
    if not name or "@" not in email or not body:
        flash("Please provide a name, valid email, and message.", "error")
        return redirect(url_for("index") + "#contact")
    db.session.add(Message(name=name, email=email, subject=subject, body=body))
    db.session.commit()
    flash("Thanks! Your message has been saved.", "success")
    return redirect(url_for("index") + "#contact")

@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("message") or "").strip()
    if not question:
        return jsonify({"answer": "Please enter a question."}), 400
    return jsonify({"answer": answer_question(question)})

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        admin = Admin.query.filter_by(username=request.form.get("username", "")).first()
        if admin and check_password_hash(admin.password_hash, request.form.get("password", "")):
            session["admin_id"] = admin.id
            return redirect(url_for("admin_dashboard"))
        flash("Invalid username or password.", "error")
    return render_template("login.html")

@app.get("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("index"))

@app.get("/admin")
@admin_required
def admin_dashboard():
    return render_template("admin.html", projects=Project.query.order_by(Project.id.desc()).all(),
                           skills=Skill.query.order_by(Skill.id.desc()).all(),
                           messages=Message.query.order_by(Message.created_at.desc()).all())

@app.post("/admin/projects")
@admin_required
def add_project():
    db.session.add(Project(
        title=request.form["title"].strip(), category=request.form.get("category", "Web Development"),
        description=request.form["description"].strip(), tech_stack=request.form.get("tech_stack", ""),
        github_url=request.form.get("github_url", ""), live_url=request.form.get("live_url", ""),
        featured=bool(request.form.get("featured"))
    ))
    db.session.commit()
    flash("Project added.", "success")
    return redirect(url_for("admin_dashboard"))

@app.post("/admin/projects/<int:item_id>/delete")
@admin_required
def delete_project(item_id):
    item = Project.query.get_or_404(item_id)
    db.session.delete(item); db.session.commit()
    flash("Project deleted.", "success")
    return redirect(url_for("admin_dashboard"))

@app.post("/admin/skills")
@admin_required
def add_skill():
    try:
        proficiency = max(0, min(100, int(request.form.get("proficiency", 70))))
    except ValueError:
        proficiency = 70
    db.session.add(Skill(name=request.form["name"].strip(),
                         category=request.form.get("category", "Technical"),
                         proficiency=proficiency))
    db.session.commit()
    flash("Skill added.", "success")
    return redirect(url_for("admin_dashboard"))

@app.post("/admin/skills/<int:item_id>/delete")
@admin_required
def delete_skill(item_id):
    item = Skill.query.get_or_404(item_id)
    db.session.delete(item); db.session.commit()
    flash("Skill deleted.", "success")
    return redirect(url_for("admin_dashboard"))

@app.post("/admin/messages/<int:item_id>/read")
@admin_required
def mark_read(item_id):
    item = Message.query.get_or_404(item_id)
    item.is_read = True; db.session.commit()
    return redirect(url_for("admin_dashboard"))

def seed_data():
    if not Project.query.first():
        db.session.add_all([
            Project(title="Responsive Personal Portfolio", category="Web Development",
                    description="A mobile-first portfolio demonstrating Flexbox, CSS Grid, responsive breakpoints, transitions and keyframe animation.",
                    tech_stack="HTML, CSS, JavaScript, Flask", featured=True),
            Project(title="Student Performance Explorer", category="AI / Machine Learning",
                    description="A sample analytics concept for exploring student performance indicators and communicating insights through visual summaries.",
                    tech_stack="Python, Pandas, Scikit-learn", featured=True),
            Project(title="Smart FAQ Assistant", category="NLP",
                    description="A lightweight TF-IDF retrieval assistant that matches visitor questions to curated portfolio information.",
                    tech_stack="Python, scikit-learn, Flask", featured=False)
        ])
    if not Skill.query.first():
        db.session.add_all([
            Skill(name="HTML5", category="Frontend", proficiency=90),
            Skill(name="CSS3 / Responsive Design", category="Frontend", proficiency=85),
            Skill(name="JavaScript", category="Frontend", proficiency=75),
            Skill(name="Python", category="Programming", proficiency=85),
            Skill(name="Machine Learning", category="AI / ML", proficiency=70),
            Skill(name="SQL", category="Database", proficiency=75)
        ])
    if not Admin.query.first():
        username = os.getenv("ADMIN_USERNAME", "admin")
        password = os.getenv("ADMIN_PASSWORD", "ChangeMe123!")
        db.session.add(Admin(username=username, password_hash=generate_password_hash(password)))
    db.session.commit()

with app.app_context():
    db.create_all()
    seed_data()

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "1") == "1")

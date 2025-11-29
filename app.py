from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database
db = SQLAlchemy(app)

# ------------------ MODEL ------------------
class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)
    instructor = db.Column(db.String(100), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comments = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ------------------ CREATE DATABASE ------------------
if not os.path.exists("feedback.db"):
    with app.app_context():
        db.create_all()
        print("✅ Database created successfully!")

# ------------------ ROUTES ------------------

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Feedback Form Page
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        try:
            name = request.form['name']
            course = request.form['course']
            instructor = request.form['instructor']
            rating = int(request.form['rating'])
            comments = request.form['comments']

            new_feedback = Feedback(
                name=name,
                course=course,
                instructor=instructor,
                rating=rating,
                comments=comments
            )
            db.session.add(new_feedback)
            db.session.commit()

            return render_template('result.html', name=name, course=course, rating=rating)
        except Exception as e:
            return f"<h3 style='color:red;'>❌ Error: {e}</h3>"

    return render_template('feedback_form.html')

# Admin Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # ERP style admin credentials
        if username == 'admin' and password == 'admin123':
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials. Try again.")
    return render_template('login.html')

# Admin Dashboard Page
@app.route('/admin')
def admin_dashboard():
    feedbacks = Feedback.query.order_by(Feedback.created_at.desc()).all()
    return render_template('admin_dashboard.html', feedbacks=feedbacks)

# ------------------ MAIN ------------------
if __name__ == '__main__':
    app.run(debug=True)

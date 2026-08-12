import os
from datetime import datetime
from functools import wraps

from flask import Flask, abort, flash, render_template, redirect, request, session, url_for
from pymongo import MongoClient
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key')

MONGODB_URI = os.environ.get('MONGODB_URI', 'mongodb://localhost:27017/learnhub')
mongo_client = MongoClient(MONGODB_URI)
mongo_db = mongo_client.get_default_database()
if mongo_db is None:
    mongo_db = mongo_client['learnhub']
users = mongo_db.users

def get_current_user():
    email = session.get('user_email')
    if not email:
        return None
    return users.find_one({'email': email})


def login_required(route):
    @wraps(route)
    def wrapper(*args, **kwargs):
        if not session.get('user_email'):
            flash('Please sign in to access that page.')
            return redirect(url_for('login'))
        return route(*args, **kwargs)
    return wrapper

COURSES = [
    {
        "id": "ui-ux-design",
        "title": "UI/UX Design Masterclass",
        "category": "Design",
        "level": "Beginner",
        "rating": 4.9,
        "students": "12.4k",
        "duration": "6 weeks",
        "price": "$99",
        "language": "English",
        "badge": "Popular",
        "image": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=900&q=80",
        "description": "Learn the foundations of digital product design, user flows, wireframes, and polished interfaces that delight users.",
        "instructor": "Maya Chen",
        "lessons": [
            "Design thinking essentials",
            "Wireframes and user journeys",
            "Color, typography, and spacing",
            "Responsive design systems",
            "UX research and testing"
        ],
        "outcomes": [
            "Create meaningful user-centered interfaces",
            "Build a complete design portfolio case study",
            "Work with modern design tools confidently"
        ],
        "progress": 72,
        "next_lesson": "Creating a landing page design system"
    },
    {
        "id": "python-for-beginners",
        "title": "Python for Beginners",
        "category": "Development",
        "level": "Beginner",
        "rating": 4.8,
        "students": "30.1k",
        "duration": "8 weeks",
        "price": "$129",
        "language": "English",
        "badge": "New",
        "image": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=900&q=80",
        "description": "Start your coding journey with Python fundamentals, problem-solving exercises, and real-world project practice.",
        "instructor": "Daniel Brooks",
        "lessons": [
            "Python syntax and variables",
            "Conditionals and loops",
            "Functions and modules",
            "Working with files and data",
            "Building mini projects"
        ],
        "outcomes": [
            "Write clean Python scripts",
            "Understand core programming concepts",
            "Build beginner-level projects with confidence"
        ],
        "progress": 54,
        "next_lesson": "Working with dictionaries and JSON"
    },
    {
        "id": "digital-marketing",
        "title": "Digital Marketing Fundamentals",
        "category": "Marketing",
        "level": "Intermediate",
        "rating": 4.7,
        "students": "18.6k",
        "duration": "5 weeks",
        "price": "$89",
        "language": "English",
        "badge": "Trending",
        "image": "https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=900&q=80",
        "description": "Build a practical marketing strategy using content, SEO, paid ads, and analytics to drive measurable growth.",
        "instructor": "Sophia Ramirez",
        "lessons": [
            "Marketing funnels and positioning",
            "SEO foundations and keyword research",
            "Social media growth strategies",
            "Paid advertising basics",
            "Analytics and reporting"
        ],
        "outcomes": [
            "Develop a full marketing plan",
            "Measure campaign performance",
            "Create audience-first content strategies"
        ],
        "progress": 61,
        "next_lesson": "Turning metrics into optimization decisions"
    },
    {
        "id": "data-analytics",
        "title": "Data Analytics for Business",
        "category": "Business",
        "level": "Intermediate",
        "rating": 4.9,
        "students": "22.8k",
        "duration": "7 weeks",
        "price": "$149",
        "language": "English",
        "badge": "Top Rated",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=900&q=80",
        "description": "Turn raw data into actionable business decisions using dashboards, storytelling, and core analytical tools.",
        "instructor": "Alicia Turner",
        "lessons": [
            "Data fundamentals and cleaning",
            "Dashboard design and metrics",
            "Excel and SQL basics",
            "Visualization best practices",
            "Decision-making frameworks"
        ],
        "outcomes": [
            "Interpret business metrics with confidence",
            "Create dashboard-ready visual narratives",
            "Support cross-functional business decisions"
        ],
        "progress": 38,
        "next_lesson": "Designing clear executive dashboards"
    },
    {
        "id": "product-management",
        "title": "Product Management Essentials",
        "category": "Business",
        "level": "Intermediate",
        "rating": 4.8,
        "students": "9.4k",
        "duration": "4 weeks",
        "price": "$110",
        "language": "English",
        "badge": "Career Track",
        "image": "https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=900&q=80",
        "description": "Master product discovery, roadmapping, prioritization, and stakeholder communication with practical frameworks.",
        "instructor": "Liam Foster",
        "lessons": [
            "Understanding product strategy",
            "Customer discovery and validation",
            "Prioritization and roadmaps",
            "Cross-functional collaboration",
            "Launching and measuring outcomes"
        ],
        "outcomes": [
            "Lead product conversations with clarity",
            "Prioritize high-impact work",
            "Create a product strategy from ideation to launch"
        ],
        "progress": 83,
        "next_lesson": "Using experiment data to shape the roadmap"
    },
    {
        "id": "web-development",
        "title": "Modern Web Development",
        "category": "Development",
        "level": "Advanced",
        "rating": 4.9,
        "students": "26.7k",
        "duration": "10 weeks",
        "price": "$199",
        "language": "English",
        "badge": "Bootcamp",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=900&q=80",
        "description": "Build production-ready web apps with modern JavaScript, responsive design, and deployment workflows used by teams today.",
        "instructor": "Noah Patel",
        "lessons": [
            "Frontend architecture",
            "JavaScript and DOM interactions",
            "API-driven app design",
            "Authentication and state management",
            "Deploying to production"
        ],
        "outcomes": [
            "Build complete web applications",
            "Deploy and maintain real projects",
            "Write scalable frontend code for production"
        ],
        "progress": 28,
        "next_lesson": "Connecting frontend apps to real APIs"
    }
]

ENROLLED_COURSES = [COURSES[0], COURSES[1], COURSES[3]]


@app.route('/')
def home():
    # Redirect root to the courses/explore page per product requirement
    return redirect(url_for('courses'))


@app.route('/courses')
def courses():
    return render_template('courses.html', courses=COURSES)


@app.route('/course/<course_id>')
def course_detail(course_id):
    course = next((item for item in COURSES if item['id'] == course_id), None)
    if course is None:
        abort(404)
    return render_template('course_detail.html', course=course)


@app.route('/enrolled')
def enrolled_courses():
    return render_template('enrolled.html', courses=ENROLLED_COURSES)


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if session.get('user_email'):
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        if not first_name or not last_name or not email or not password:
            flash('Please complete all signup fields.')
            return render_template('signup.html')

        if password != confirm_password:
            flash('Passwords do not match.')
            return render_template('signup.html')

        now = datetime.utcnow()
        users.update_one(
            {'email': email},
            {
                '$set': {
                    'first_name': first_name,
                    'last_name': last_name,
                    'password': generate_password_hash(password),
                    'updated_at': now,
                    'last_login': now,
                    # ensure enrolled field exists and is preserved on updates
                    'enrolled': []
                },
                '$setOnInsert': {
                    'created_at': now
                }
            },
            upsert=True
        )

        session['user_email'] = email
        session['user_name'] = first_name
        flash('Account saved successfully. Welcome to LearnHub!')
        return redirect(url_for('dashboard'))

    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('user_email'):
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = users.find_one({'email': email})
        if not user or not check_password_hash(user.get('password', ''), password):
            flash('Invalid email or password.')
            return render_template('login.html')

        session['user_email'] = user['email']
        session['user_name'] = user.get('first_name')
        users.update_one({'email': email}, {'$set': {'last_login': datetime.utcnow()}})
        flash('Welcome back, {}!'.format(user.get('first_name', 'Learner')))
        return redirect(url_for('dashboard'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.')
    return redirect(url_for('home'))


@app.route('/dashboard')
@login_required
def dashboard():
    user = get_current_user()
    if not user:
        session.clear()
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=user, courses=ENROLLED_COURSES)


@app.route('/dummy')
@login_required
def dummy():
    user = get_current_user()
    if not user:
        session.clear()
        return redirect(url_for('login'))
    return render_template('dummy.html', user=user)


@app.route('/profile')
@login_required
def profile():
    user = get_current_user()
    if not user:
        flash('User not found, please sign in again.')
        session.clear()
        return redirect(url_for('login'))

    # Map user's enrolled course ids (stored in MongoDB) to course objects
    enrolled_ids = user.get('enrolled', []) if user else []
    enrolled_courses = [c for c in COURSES if c['id'] in enrolled_ids]

    return render_template('profile.html', user=user, courses=enrolled_courses)


@app.route('/enroll/<course_id>', methods=['POST', 'GET'])
@login_required
def enroll(course_id):
    user = get_current_user()
    if not user:
        flash('Please sign in to enroll in courses.')
        return redirect(url_for('login'))

    # ensure course exists
    course = next((c for c in COURSES if c['id'] == course_id), None)
    if not course:
        flash('Course not found.')
        return redirect(url_for('courses'))

    users.update_one({'email': user['email']}, {'$addToSet': {'enrolled': course_id}, '$set': {'updated_at': datetime.utcnow()}})
    flash(f'Enrolled in {course["title"]} — it will appear on your profile.')
    return redirect(url_for('profile'))


@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)

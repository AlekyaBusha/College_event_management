# pip install flask mysql-connector-python
from flask import Flask, render_template, request, redirect, flash, session
from datetime import datetime
import mysql.connector

app = Flask(__name__)
app.secret_key = 'secret123'

COLLEGE_NAME = "Malla Reddy Engineering College"

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="college_events"
    )

FESTS = {
    "technical": {
        "name": "Technical Fest",
        "tagline": "Innovate. Build. Compete.",
        "description": "Join us for an exciting Technical Fest featuring coding competitions, hackathons, robotics challenges, paper presentations, and tech quizzes. Showcase your technical skills and win exciting prizes!",
        "logo": "technical_logo.png",
        "emoji": "💻",
        "color": "#00d4ff",
        "events": [
            {"id": "tech_hackathon", "name": "Hackathon", "description": "24-hour coding marathon. Build innovative solutions to real-world problems. Team of 2–4 members.", "date": "2026-06-10", "time": "09:00 AM", "venue": "CSE Block, Lab 301", "deadline": "2026-06-05", "prize": "₹10,000"},
            {"id": "tech_coding", "name": "Coding Contest", "description": "Solve algorithmic problems under time pressure. Individual participation. Multiple rounds.", "date": "2026-06-12", "time": "10:00 AM", "venue": "CSE Block, Lab 202", "deadline": "2026-06-07", "prize": "₹5,000"},
            {"id": "tech_robotics", "name": "Robotics Challenge", "description": "Design and program a robot to complete obstacle courses. Team of 3 members max.", "date": "2026-06-15", "time": "11:00 AM", "venue": "Mechanical Workshop", "deadline": "2026-06-10", "prize": "₹8,000"},
            {"id": "tech_paper", "name": "Paper Presentation", "description": "Present your research paper on emerging technologies. Individual or pair.", "date": "2026-06-18", "time": "09:30 AM", "venue": "Seminar Hall A", "deadline": "2026-06-13", "prize": "₹3,000"},
            {"id": "tech_quiz", "name": "Tech Quiz", "description": "Test your technical knowledge across CS, Electronics, and general tech. Team of 2.", "date": "2026-06-20", "time": "02:00 PM", "venue": "Auditorium", "deadline": "2026-06-15", "prize": "₹2,000"},
        ]
    },
    "cultural": {
        "name": "Cultural Fest",
        "tagline": "Express. Perform. Celebrate.",
        "description": "Experience the vibrant Cultural Fest with dance, music, drama, art, and fashion. Let your creativity shine on the grand stage!",
        "logo": "cultural_logo.png",
        "emoji": "🎭",
        "color": "#ff6b9d",
        "events": [
            {"id": "cult_dance", "name": "Dance Competition", "description": "Solo or group dance — classical, western, folk, or fusion. Express your rhythm on stage.", "date": "2026-07-05", "time": "05:00 PM", "venue": "Main Auditorium", "deadline": "2026-06-28", "prize": "₹7,000"},
            {"id": "cult_music", "name": "Music Competition", "description": "Solo singing, instrumental, or band performance. All genres welcome.", "date": "2026-07-07", "time": "04:00 PM", "venue": "Open Air Theatre", "deadline": "2026-06-30", "prize": "₹6,000"},
            {"id": "cult_drama", "name": "Drama / Skit", "description": "Short play or skit (10–15 min). Team of 4–8 members. Any language.", "date": "2026-07-10", "time": "06:00 PM", "venue": "Main Auditorium", "deadline": "2026-07-03", "prize": "₹5,000"},
            {"id": "cult_art", "name": "Art Exhibition", "description": "Painting, sketching, digital art, or sculpture. Individual participation.", "date": "2026-07-05", "time": "10:00 AM", "venue": "Art Gallery, Block D", "deadline": "2026-06-27", "prize": "₹4,000"},
            {"id": "cult_fashion", "name": "Fashion Show", "description": "Theme-based fashion show. Group of 6–12. Traditional, fusion, or designer wear.", "date": "2026-07-12", "time": "07:00 PM", "venue": "Main Auditorium", "deadline": "2026-07-05", "prize": "₹9,000"},
        ]
    },
    "sports": {
        "name": "Sports Fest",
        "tagline": "Play. Win. Inspire.",
        "description": "Gear up for the ultimate Sports Fest with cricket, football, basketball, volleyball, and athletics. Show your sporting spirit and compete for glory!",
        "logo": "sports_logo.png",
        "emoji": "🏆",
        "color": "#ff9500",
        "events": [
            {"id": "sports_cricket", "name": "Cricket Tournament", "description": "T10 format cricket tournament. Team of 11 + 2 substitutes. Department vs Department.", "date": "2026-06-25", "time": "07:00 AM", "venue": "College Cricket Ground", "deadline": "2026-06-20", "prize": "₹15,000"},
            {"id": "sports_football", "name": "Football Tournament", "description": "5-a-side football. Knockout format. Team of 5 + 2 substitutes.", "date": "2026-06-27", "time": "06:30 AM", "venue": "Football Ground", "deadline": "2026-06-21", "prize": "₹10,000"},
            {"id": "sports_basketball", "name": "Basketball", "description": "3-on-3 basketball tournament. Fast-paced knockout rounds.", "date": "2026-06-28", "time": "08:00 AM", "venue": "Basketball Court", "deadline": "2026-06-22", "prize": "₹6,000"},
            {"id": "sports_volleyball", "name": "Volleyball", "description": "Standard volleyball tournament. Team of 6 + 2 substitutes.", "date": "2026-06-29", "time": "09:00 AM", "venue": "Volleyball Court", "deadline": "2026-06-23", "prize": "₹5,000"},
            {"id": "sports_athletics", "name": "Athletics", "description": "Track events: 100m, 200m, 400m, relay. Individual registration per event.", "date": "2026-06-30", "time": "06:00 AM", "venue": "College Athletic Track", "deadline": "2026-06-24", "prize": "₹3,000"},
        ]
    }
}


def enrich_fests():
    today = datetime.today().date()
    result = {}
    for key, fest in FESTS.items():
        f = dict(fest)
        events = []
        any_open = False
        for ev in fest["events"]:
            e = dict(ev)
            dl = datetime.strptime(ev["deadline"], "%Y-%m-%d").date()
            ed = datetime.strptime(ev["date"], "%Y-%m-%d").date()
            e["is_open"] = dl >= today
            e["deadline_fmt"] = dl.strftime("%d %b %Y")
            e["date_fmt"] = ed.strftime("%d %b %Y")
            if e["is_open"]:
                any_open = True
            events.append(e)
        f["events"] = events
        f["any_open"] = any_open
        result[key] = f
    return result


@app.route('/')
def home():
    fests = enrich_fests()
    return render_template('home.html', fests=fests, college=COLLEGE_NAME)


@app.route('/fest/<fest_key>')
def fest_detail(fest_key):
    fests = enrich_fests()
    if fest_key not in fests:
        return "Fest not found", 404
    fest = fests[fest_key]
    return render_template('fest_detail.html', fest=fest, fest_key=fest_key, college=COLLEGE_NAME)


@app.route('/fest/<fest_key>/register/<event_id>', methods=['POST'])
def event_register(fest_key, event_id):
    fests = enrich_fests()
    if fest_key not in fests:
        return "Fest not found", 404
    fest = fests[fest_key]
    event = next((e for e in fest["events"] if e["id"] == event_id), None)
    if not event:
        return "Event not found", 404

    # CHECK 1: Deadline passed
    if not event["is_open"]:
        flash(f"Registration for '{event['name']}' is closed. Deadline was {event['deadline_fmt']}.", "closed")
        return redirect(f'/fest/{fest_key}')

    try:
        name       = request.form['name'].strip()
        email      = request.form['email'].strip()
        rollno     = request.form['rollno'].strip().upper()
        branch     = request.form['branch'].strip()   # ✅ FIXED: matches fest_detail.html field name="branch"
        section    = request.form['section'].strip()

        db = get_db()
        cursor = db.cursor(dictionary=True)

        # CHECK 2: Already registered (rollno + event_id stored as fest_key)
        cursor.execute(
            "SELECT id FROM fest_registrations WHERE rollno = %s AND fest_key = %s",
            (rollno, event_id)
        )
        if cursor.fetchone():
            flash(f"Roll No {rollno} has already registered for '{event['name']}'. Each student can register only once per event.", "duplicate")
        else:
            cursor.execute(
                "INSERT INTO fest_registrations (name, email, rollno, branch, section, fest_key, registered_on) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                (name, email, rollno, branch, section, event_id, datetime.now())
            )
            db.commit()
            flash(f"Successfully registered for '{event['name']}'! Confirmation will be sent to {email}. Best of luck!", "success")

        cursor.close()
        db.close()

    except Exception as e:
        flash(f"Something went wrong: {str(e)}", "error")

    return redirect(f'/fest/{fest_key}')


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        if request.form['username'] == "admin" and request.form['password'] == "admin123":
            session['admin'] = True
            return redirect('/dashboard')
        else:
            flash("Invalid credentials", "error")
    return render_template('admin_login.html', college=COLLEGE_NAME)


@app.route('/dashboard')
def dashboard():
    if not session.get('admin'):
        return redirect('/admin')
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM events ORDER BY date DESC")
    events = cursor.fetchall()
    try:
        cursor.execute("SELECT * FROM fest_registrations ORDER BY registered_on DESC")
        fest_regs = cursor.fetchall()
    except Exception:
        fest_regs = []
    cursor.close()
    db.close()
    return render_template('admin_dashboard.html', events=events, fest_registrations=fest_regs, fests=FESTS, college=COLLEGE_NAME)


@app.route('/dashboard/post_event', methods=['POST'])
def post_event():
    if not session.get('admin'):
        return redirect('/admin')
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO events (title, category, date, description) VALUES (%s,%s,%s,%s)",
            (request.form['title'], request.form['category'], request.form['date'], request.form.get('description',''))
        )
        db.commit()
        cursor.close()
        db.close()
        flash("Event posted successfully!", "success")
    except Exception as e:
        flash(f"Error: {str(e)}", "error")
    return redirect('/dashboard')


@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import pymysql
from pymysql.cursors import DictCursor
    
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "$hemanth1",
    "database": "student_portal",
    "cursorclass": DictCursor,
    "autocommit": True,
}

def get_db_connection():
    return pymysql.connect(**DB_CONFIG)

app = Flask(__name__)
app.secret_key = "super-secret-key"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register_student():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, course_name FROM courses ORDER BY course_name;")
            courses = cur.fetchall()

        if request.method == "POST":
            name = request.form["name"].strip()
            email = request.form["email"].strip()
            course_id = request.form["course"]

            if not name or not email or not course_id:
                flash("⚠️ All fields are required!", "warning")
                return render_template("register.html", courses=courses)

            with conn.cursor() as cur:
                cur.execute("SELECT course_name FROM courses WHERE id=%s;", (course_id,))
                course = cur.fetchone()
                if not course:
                    flash("Invalid course selected!", "danger")
                    return render_template("register.html", courses=courses)

                cur.execute(
                    "INSERT INTO students (name, email, course) VALUES (%s, %s, %s);",
                    (name, email, course["course_name"]),
                )
                flash("✅ Student registered successfully!", "success")
                return redirect(url_for("students_list"))

        return render_template("register.html", courses=courses)
    finally:
        conn.close()

@app.route("/students")
def students_list():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students ORDER BY id DESC;")
            students = cur.fetchall()
        return render_template("students.html", students=students)
    finally:
        conn.close()

@app.route("/courses")
def courses_list():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM courses ORDER BY id;")
            courses = cur.fetchall()
        return render_template("courses.html", courses=courses)
    finally:
        conn.close()

@app.route("/add_course", methods=["GET", "POST"])
def add_course():
    if request.method == "POST":
        course_name = request.form["course_name"].strip()
        if not course_name:
            flash("⚠️ Course name is required!", "warning")
            return render_template("add_course.html")

        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT id FROM courses WHERE course_name=%s;", (course_name,))
                exists = cur.fetchone()
                if exists:
                    flash("ℹ️ Course already exists!", "info")
                    return redirect(url_for("courses_list"))

                cur.execute("INSERT INTO courses (course_name) VALUES (%s);", (course_name,))
                flash("✅ Course added successfully!", "success")
                return redirect(url_for("courses_list"))
        finally:
            conn.close()
    return render_template("add_course.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    user_msg = data.get("message", "").lower()

    if "register" in user_msg:
        reply = "You can register using the signup form on the homepage."
    elif "login" in user_msg:
        reply = "Enter your username and password on the login page."
    elif "marks" in user_msg:
        reply = "Marks are available in your profile under 'Results'."
    elif "course" in user_msg:
        reply = "You can view available courses in the 'Courses' section."
    elif "student list" in user_msg:
        reply = "You can check the list of all registered students in the Students section."
    elif "hello" in user_msg or "hi" in user_msg:
        reply = "Hello! How can I assist you today?"
    else:
        reply = "Hi! I'm your Student Assistant Bot. Ask me about registration, login, or marks."

    return jsonify({"reply": reply})

@app.route("/chatbot")
def chatbot_page():
    return render_template("chat.html")

if __name__ == "__main__":
    app.run(debug=True, port = 5001)
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "selenium-practical-secret"

users = {
    "student@example.com": {"name": "Student", "password": "Test@12345"}
}

posts = [
    {"name": "Aarav", "text": "Welcome to SocialConnect!"},
    {"name": "Priya", "text": "Learning Selenium automation today."}
]

@app.route("/")
def index():
    return redirect(url_for("home" if "user" in session else "login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if not email:
            error = "Email is required"
        elif not password:
            error = "Password is required"
        elif email not in users or users[email]["password"] != password:
            error = "Invalid email or password"
        else:
            session["user"] = email
            return redirect(url_for("home"))
    return render_template("login.html", error=error)

@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""
    success = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")
        if not name:
            error = "Name is required"
        elif not email:
            error = "Email is required"
        elif "@" not in email or "." not in email.split("@")[-1]:
            error = "Enter a valid email address"
        elif not password:
            error = "Password is required"
        elif password != confirm:
            error = "Passwords do not match"
        elif email in users:
            error = "Email already registered"
        else:
            users[email] = {"name": name, "password": password}
            success = "Registration successful! Please login."
    return render_template("register.html", error=error, success=success)

@app.route("/home")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    user = users[session["user"]]
    return render_template("home.html", name=user["name"], email=session["user"], posts=posts)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)

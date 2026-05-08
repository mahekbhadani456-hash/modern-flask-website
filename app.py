from flask import Flask, render_template, request, session, redirect
import os

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/uploads"

app.secret_key = "secret123"

# =========================================
# FAKE DATABASE
# =========================================

users = {}

# Admin credentials
admin_username = "admin"
admin_password = "12345"

# =========================================
# HOME PAGE
# =========================================

@app.route("/")
def home():
    return render_template("home.html")

# =========================================
# ABOUT PAGE
# =========================================

@app.route("/about")
def about():
    return render_template("about.html")

# =========================================
# PORTFOLIO PAGE
# =========================================

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

# =========================================
# SIGNUP PAGE
# =========================================

@app.route("/signup")
def signup():
    return render_template("signup.html")

# =========================================
# REGISTER USER
# =========================================

@app.route("/register", methods=["POST"])
def register():

    username = request.form.get("username")
    password = request.form.get("password")

    # validation
    if not username or not password:
        return "Please fill all fields"

    # check existing user
    if username in users:
        return "Username already exists"

    # save user
    users[username] = password

    return redirect("/login")

# =========================================
# LOGIN PAGE
# =========================================

@app.route("/login")
def login():
    return render_template("login.html")

# =========================================
# LOGIN USER
# =========================================

@app.route("/loginuser", methods=["POST"])
def loginuser():

    username = request.form.get("username")
    password = request.form.get("password")

    # check user
    if username in users and users[username] == password:

        session["user"] = username

        return redirect("/dashboard")

    return "Invalid Username or Password"

# =========================================
# USER DASHBOARD
# =========================================

@app.route("/dashboard")
def dashboard():

    if "user" in session:

        username = session["user"]

        return render_template(
            "dashboard.html",
            username=username
        )

    return redirect("/login")

# =========================================
# LOGOUT
# =========================================

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")

# =========================================
# ADMIN LOGIN PAGE
# =========================================

@app.route("/admin")
def admin():
    return render_template("admin_login.html")

# =========================================
# ADMIN LOGIN
# =========================================

@app.route("/adminlogin", methods=["POST"])
def adminlogin():

    username = request.form.get("username")
    password = request.form.get("password")

    if username == admin_username and password == admin_password:

        session["admin"] = username

        return redirect("/admin/dashboard")

    return "Invalid Admin Credentials"

# =========================================
# ADMIN DASHBOARD
# =========================================

@app.route("/admin/dashboard")
def admin_dashboard():

    if "admin" in session:

        return render_template(
            "admin_dashboard.html",
            users=users
        )

    return redirect("/admin")

# =========================================
# DELETE USER
# =========================================

@app.route("/delete/<username>")
def delete_user(username):

    if "admin" in session:

        if username in users:
            users.pop(username)

        return redirect("/admin/dashboard")

    return redirect("/admin")

# =========================================
# ADMIN LOGOUT
# =========================================

@app.route("/adminlogout")
def adminlogout():

    session.pop("admin", None)

    return redirect("/admin")

#=============================================
# CONTACT AS PAGE
#=============================================

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/sendmessage", methods = ["POST"])
def sendmessage():

    name = request.form.get("name")
    email = request.form.get("email")
    subject = request.form.get("subject")
    message = request.form.get("message")

    return f"""
    <h1>Message Sent Successfully 🚀</h1>

    <h3>Name: {name}</h3>
    <h3>Email: {email}</h3>
    <h3>Subject: {subject}</h3>
    <h3>Message: {message}</h3>
    """
@app.route("/services")
def services():
    return render_template("services.html")



# =========================================
# PROFILE IMAGE UPLOAD
# =========================================

@app.route("/uploadprofile", methods=["POST"])
def uploadprofile():

    # check login
    if "user" in session:

        file = request.files.get("profile")

        # if file selected
        if file:

            # save image
            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            # save image path in session
            session["profile_image"] = file.filename

        return redirect("/profile")

    return redirect("/login")

@app.route("/profile")
def profile():

    if "user" in session:

        username = session["user"]

        image = session.get(
            "profile_image",
            "default.png"
        )

        return render_template(
            "profile.html",
            username=username,
            image=image
        )

    return redirect("/login")

# =========================================
# RUN APP
# =========================================


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

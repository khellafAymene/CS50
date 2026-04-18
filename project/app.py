from cs50 import SQL
from flask import Flask, redirect, render_template, request, session, flash, url_for
from flask_session import Session
from helpers import apology, login_required


app = Flask(__name__,static_folder="styles")

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///yourkid.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():

    row = db.execute("SELECT * FROM parents WHERE username = ?", session["user_id"])
    return render_template("dashboard.html", username=row[0])

@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()

    if request.method == "POST":
        rows = db.execute(
            "SELECT * FROM parents WHERE username = ? and password = ?",request.form.get("username").lower() , request.form.get("password")
        )
        if len(rows) != 1 :
            return redirect('login')
        session["user_id"] = rows[0]["username"]
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/templates/My_school_children.html")
@login_required
def My_school_children():
    row = db.execute("SELECT * FROM parents WHERE username = ?", session["user_id"])
    row_children = db.execute("SELECT * FROM children WHERE username = ?", session["user_id"])
    return render_template("My_school_children.html", username=row[0],children=row_children)
    



@app.route("/templates/My_children_s_results.html")
@login_required
def My_children_s_results():
    row = db.execute("SELECT * FROM parents WHERE username = ?", session["user_id"])
    row_children = db.execute("SELECT * FROM children WHERE username = ?", session["user_id"])
    re=[]

    for child in row_children:
        cup={
        "first_name":"",
        "last_name":"",
        "material_1": "",
        "material_2": "",
        "material_3": ""
    }

        row_results = db.execute("SELECT * FROM results WHERE ID = ?", child["ID"])
        for results in row_results:
            cup["first_name"] =child["first_name"]
            cup["last_name"] =child["last_name"]
            cup["material_1"] =results["material_1"]
            cup["material_2"] =results["material_2"]
            cup["material_3"] =results["material_3"]
            re.append(cup)

    
    return render_template("My_children_s_results.html", username=row[0],results=re)

@app.route("/templates/Exam_date.html")
@login_required
def Exam_date():
    row = db.execute("SELECT * FROM parents WHERE username = ?", session["user_id"])
    row_children = db.execute("SELECT DISTINCT AcademicL FROM children WHERE username = ?", session["user_id"])
    return render_template("Exam_date.html", username=row[0],children=row_children)
    

@app.route("/templates/My_children_s_absences.html")
@login_required
def My_children_s_absences():
    row = db.execute("SELECT * FROM parents WHERE username = ?", session["user_id"])
    row_children = db.execute("SELECT * FROM children WHERE username = ?", session["user_id"])
    abs=[]

    for child in row_children:
        cup={
        "first_name":"",
        "last_name":"",
        "day": "",
        "time": "",
        "reason": ""
    }

        row_absences = db.execute("SELECT * FROM absences WHERE ID = ?", child["ID"])
        for absences in row_absences:
            cup["first_name"] =child["first_name"]
            cup["last_name"] =child["last_name"]
            cup["day"] =absences["day"]
            cup["time"] =absences["time"]
            cup["reason"] =absences["reason"]
            abs.append(cup)

    
    return render_template("My_children_s_absences.html", username=row[0],absences=abs)



if __name__ == '__main__':
    app.run(debug=True)
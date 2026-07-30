from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

DATABASE = "bus_pass.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/apply")
def apply():
    return render_template("apply.html")


@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    source = request.form["source"]
    destination = request.form["destination"]
    pass_type = request.form["pass_type"]

    # Automatic Fare Calculation
    if pass_type == "Daily":
        amount = 30
    elif pass_type == "Weekly":
        amount = 150
    else:
        amount = 500

    conn = get_db()

    conn.execute("""
    INSERT INTO bus_pass
    (name,email,phone,source,destination,pass_type,amount)
    VALUES (?,?,?,?,?,?,?)
    """,(name,email,phone,source,destination,pass_type,amount))

    conn.commit()
    conn.close()

    return render_template("success.html", amount=amount)


@app.route("/admin")
def admin():

    conn = get_db()

    data = conn.execute("SELECT * FROM bus_pass").fetchall()

    conn.close()

    return render_template("admin.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)
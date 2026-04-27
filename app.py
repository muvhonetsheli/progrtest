from flask import Flask, render_template, request, redirect, url_for, jsonify
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

app = Flask(__name__)

# Database connection
def get_connection():
    return mysql.connector.connect( 
        host="localhost",
        user="root",
        password="Mueletshedz1",  # Make sure to change this if necessary
        database="user_details"
    )

# Home page - handles both GET and POST methods for login
@app.route("/", methods=["GET", "POST"])
def landing():
    if request.method == 'POST':
        email = request.form["email"]
        password = request.form["password"]
        # You can implement login authentication here
        # Check email and password against database
        return redirect(url_for("data_route"))  # Redirect to the data page after login
    return render_template("login.html")

# Data route
@app.route("/data")
def data_route():
    df = pd.read_csv("Apple_data.csv")
    data = df.to_dict(orient="records")
    return render_template("data.html", data=data)

# Login route
@app.route("/login")
def login():
    return render_template("login.html")

# Register route
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == 'POST':
        email = request.form["email"]
        password = request.form["password"]
        
        db = get_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO users_details (email, password) VALUES (%s, %s)", (email, password))
        db.commit()
        cursor.close()
        db.close()

        return redirect(url_for("login"))  # Redirect to login page after registration

    return render_template("register.html")

# Graph route
@app.route("/graphs")
def graphs():
    df = pd.read_csv('Apple_data.csv')
    year_col = df.columns[0]
    col1 = df.columns[1]
    col2 = df.columns[2]
    
    # Graph 1
    plt.figure()
    plt.plot(df[year_col], df[col1])
    plt.xlabel("Year")
    plt.ylabel(col1)
    plt.title(f"{col1} vs Year")
    plt.grid()
    plt.tight_layout()
    plt.savefig('static/graph1.png')
    plt.close()

    # Graph 2
    plt.figure()
    plt.plot(df[year_col], df[col2])
    plt.xlabel("Year")
    plt.ylabel(col2)
    plt.title(f"{col2} vs Year")
    plt.grid()
    plt.tight_layout()
    plt.savefig('static/graph2.png')
    plt.close()

    return render_template('graphs.html', c1=col1, c2=col2)

if __name__ == "__main__":
    app.run(debug=True)
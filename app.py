from flask import Flask, render_template, request, redirect
import psycopg

app = Flask("__name__")

products_list = [
    {'name': 'Keyboard', 'price': 78.2},
    {'name': 'Mouse', 'price': 28.1},
    {'name': 'Monitor', 'price': 187.4},
    {'name': 'Printer', 'price': 102.6},
    {'name': 'Camera', 'price': 55.3},
]

conn = psycopg.connect("postgresql://postgres:secret@localhost:5432/myapp")

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/products')
def products():
    return render_template("products.html", products_list=products_list)


@app.route('/users')
def users():
    cursor = conn.cursor()
    all_users = cursor.execute("SELECT * FROM users").fetchall()
    return render_template("users.html", users=all_users)


@app.route('/add/user', methods=['POST'])
def add_user():
    data = request.form
    print(data)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (id, username) VALUES (%s, %s)", (data['userid'], data['username']))
    conn.commit()
    return redirect('/users')



if __name__ == "__main__":
    app.run(debug=True)
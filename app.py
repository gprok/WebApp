from flask import Flask, render_template

app = Flask("__name__")

products_list = [
    {'name': 'Keyboard', 'price': 78.2},
    {'name': 'Mouse', 'price': 28.1},
    {'name': 'Monitor', 'price': 187.4},
    {'name': 'Printer', 'price': 102.6},
    {'name': 'Camera', 'price': 55.3},
]

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/products')
def products():
    return render_template("products.html", products_list=products_list)


if __name__ == "__main__":
    app.run(debug=True)
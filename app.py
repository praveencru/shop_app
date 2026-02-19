from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Sample products
products = ["Rice", "Sugar", "Oil", "Milk"]

# Store orders
orders = []

@app.route("/")
def home():
    return render_template("home.html", products=products)

@app.route("/order", methods=["GET", "POST"])
def order():
    if request.method == "POST":
        customer = request.form.get("customer")
        product = request.form.get("product")

        if customer and product:
            orders.append({"customer": customer, "product": product})

        return redirect("/orders")

    return render_template("order.html", products=products)

@app.route("/orders")
def view_orders():
    return render_template("orders.html", orders=orders)

if __name__ == "__main__":
    app.run(debug=True)

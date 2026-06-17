from flask import Flask, render_template

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static",
    static_url_path="/static"
)

products = [
    {"id":1,"name":"오버핏 반팔티","price":29000,"image":"/static/images/item1.jpg"},
    {"id":2,"name":"와이드 데님팬츠","price":59000,"image":"/static/images/item2.jpg"},
    {"id":3,"name":"레더 스니커즈","price":89000,"image":"/static/images/item3.jpg"}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/products")
def products_page():
    return render_template("products.html", products=products)

@app.route("/cart")
def cart():
    return render_template("cart.html")

if __name__=="__main__":
    app.run(debug=True)

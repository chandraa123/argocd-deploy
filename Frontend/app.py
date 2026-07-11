from flask import Flask
import requests
import os

app = Flask(__name__)

PRODUCT_SERVICE = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://product-service:5001/products"
)
@app.route("/")
def home():

    try:
        products = requests.get(PRODUCT_SERVICE).json()
    except:
        products = []

    html = """
    <h1>E-Commerce Store</h1>
    <hr>
    """

    for p in products:

        html += f"""
        <h3>{p['name']}</h3>
        Price : ₹{p['price']}
        <br><br>
        """

    return html

app.run(host="0.0.0.0",port=5000)
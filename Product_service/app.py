from flask import Flask,jsonify
import json

app=Flask(__name__)

@app.route("/products")
def products():

    with open("products.json") as f:
        data=json.load(f)

    return jsonify(data)

app.run(host="0.0.0.0",port=5001)
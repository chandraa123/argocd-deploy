from flask import Flask,request,jsonify
import requests
import os

app=Flask(__name__)

PAYMENT = os.getenv(
    "PAYMENT_SERVICE_URL",
    "http://payment-service:5003/pay"
)

@app.route("/order",methods=["POST"])
def order():

    payment=requests.post(PAYMENT,json=request.json).json()

    return jsonify({
        "status":"Order Created",
        "payment":payment
    })

app.run(host="0.0.0.0",port=5002)
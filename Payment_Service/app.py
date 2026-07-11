from flask import Flask,request,jsonify
import requests
import os

app=Flask(__name__)

NOTIFY = os.getenv(
    "NOTIFICATION_SERVICE_URL",
    "http://notification-service:5004/notify"
)

@app.route("/pay",methods=["POST"])
def pay():

    notify=requests.post(NOTIFY,json=request.json).json()

    return jsonify({
        "payment":"Success",
        "notification":notify
    })

app.run(host="0.0.0.0",port=5003)
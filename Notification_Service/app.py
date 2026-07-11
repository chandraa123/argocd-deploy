from flask import Flask,jsonify

app=Flask(__name__)

@app.route("/notify",methods=["POST"])
def notify():

    return jsonify({
        "notification":"Email Sent Successfully"
    })

app.run(host="0.0.0.0",port=5004)
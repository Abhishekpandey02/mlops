from flask import Flask, render_template, request
import numpy as np
import pickle
<<<<<<< HEAD

app = Flask(__name__)

# Load trained model
model = pickle.load(open("models/fraud_model.pkl", "rb"))

# Load label encoder
=======
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://admin:password@mongodb:27017/")

db = client["fraud_detection"]

collection = db["predictions"]

# Load Model
model = pickle.load(open("models/fraud_model.pkl", "rb"))

>>>>>>> a7aa8e5f38626d34404fb7dfa0a3db3eb72760de
encoder = pickle.load(open("models/label_encoder.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    step = int(request.form["step"])

    transaction_type = request.form["type"]

    amount = float(request.form["amount"])

    oldbalanceOrg = float(request.form["oldbalanceOrg"])

    newbalanceOrig = float(request.form["newbalanceOrig"])

    oldbalanceDest = float(request.form["oldbalanceDest"])

    newbalanceDest = float(request.form["newbalanceDest"])

    isFlaggedFraud = int(request.form["isFlaggedFraud"])

    # Encode type
    type_encoded = encoder.transform([transaction_type])[0]

<<<<<<< HEAD
    # Prepare features
=======
>>>>>>> a7aa8e5f38626d34404fb7dfa0a3db3eb72760de
    features = np.array([[
        step,
        type_encoded,
        amount,
        oldbalanceOrg,
        newbalanceOrig,
        oldbalanceDest,
        newbalanceDest,
        isFlaggedFraud
    ]])

<<<<<<< HEAD
    # Prediction
=======
>>>>>>> a7aa8e5f38626d34404fb7dfa0a3db3eb72760de
    prediction = model.predict(features)

    if prediction[0] == 1:
        result = "Fraud Transaction Detected"
    else:
        result = "Safe Transaction"

<<<<<<< HEAD
=======
    # Store in MongoDB
    data = {

        "step": step,

        "transaction_type": transaction_type,

        "amount": amount,

        "oldbalanceOrg": oldbalanceOrg,

        "newbalanceOrig": newbalanceOrig,

        "oldbalanceDest": oldbalanceDest,

        "newbalanceDest": newbalanceDest,

        "isFlaggedFraud": isFlaggedFraud,

        "prediction": result,

        "timestamp": datetime.now()

    }

    collection.insert_one(data)

>>>>>>> a7aa8e5f38626d34404fb7dfa0a3db3eb72760de
    return render_template(
        "index.html",
        prediction_text=result
    )

if __name__ == "__main__":
<<<<<<< HEAD
    app.run(debug=True, port=4040)
=======
    app.run(host="0.0.0.0", debug=True, port=5000)
>>>>>>> a7aa8e5f38626d34404fb7dfa0a3db3eb72760de

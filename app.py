from flask import Flask, render_template, request
import numpy as np
from tensorflow.keras.models import load_model
import joblib

app = Flask(__name__)

# load model and scaler
model = load_model("fraud_model.h5")
scaler = joblib.load("scaler.pkl")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    values = [float(x) for x in request.form.values()]
    data = np.array(values).reshape(1, -1)
    data = scaler.transform(data)

    prediction = model.predict(data)[0][0]

    if prediction > 0.5:
        result = "Fraud Transaction ❌"
    else:
        result = "Legitimate Transaction ✅"

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        features = []
        for i in range(1, 31):
            value = float(request.form[f"f{i}"])
            features.append(value)

        prediction = model.predict([features])[0]
        result = "PHISHING ⚠️" if prediction == 1 else "LEGIT ✅"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)

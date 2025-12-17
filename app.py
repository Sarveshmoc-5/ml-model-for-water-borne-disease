from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

risk_map = {
    0: ("Low", ["None (Safe Water)"]),
    1: ("Medium", ["Diarrhea", "Dysentery"]),
    2: ("High", ["Cholera", "Typhoid", "Hepatitis A"])
}

@app.route("/", methods=["GET", "POST"])
def dashboard():
    risk = None
    diseases = []

    if request.method == "POST":
        temp = float(request.form["temperature"])
        rain = float(request.form["rainfall"])
        turb = float(request.form["turbidity"])
        ph = float(request.form["ph"])

        prediction = model.predict([[temp, rain, turb, ph]])[0]
        risk, diseases = risk_map[prediction]

    return render_template(
        "dashboard.html",
        risk=risk,
        diseases=diseases
    )

if __name__ == "__main__":
    app.run(debug=True)

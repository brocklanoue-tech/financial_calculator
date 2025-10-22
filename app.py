from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    income = float(request.form["income"])
    frequency = request.form["frequency"]

    needs = income * 0.5
    wants = income * 0.3
    savings = income * 0.2

    result = f"""
    <div style='
        font-family: Arial; 
        background-color: #f4f4f9; 
        padding: 20px; 
        border-radius: 12px; 
        width: fit-content;
        margin: 20px auto;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.1);'>
        <h2 style='color: #333;'>Results for your {frequency} income of ${income:,.2f}</h2>
        <p>💰 <b>Needs:</b> ${needs:,.2f}</p>
        <p>🎮 <b>Wants:</b> ${wants:,.2f}</p>
        <p>🏦 <b>Savings:</b> ${savings:,.2f}</p>
    """

    if income >= 1000000:
        result += "<p style='color: green;'>You finna be rich boy 💸</p>"
    elif income <= 10000:
        result += "<p style='color: red;'>You broke lil boy… but I believe in you 😅</p>"
    else:
        result += "<p style='color: orange;'>Keep grinding! You’re on your way up 💪</p>"

    result += "</div>"

    return result

if __name__ == "__main__":
    app.run(debug=True)
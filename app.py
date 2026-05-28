from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    features = np.array([[
        data['income'],
        data['spending'],
        data['savings'],
        data['debt'],
        data['credit_util'],
        data['investments']
    ]])

    # 🔥 Probability prediction
    probs = model.predict_proba(features)[0]
    classes = model.classes_
    prob_dict = dict(zip(classes, probs))

    prediction = max(prob_dict, key=prob_dict.get)

    # 🎯 Score from probability
    score = int(prob_dict.get("high", 0) * 100)

    # 🧠 Explanation
    explanation = []

    if data['debt'] > 20000:
        explanation.append("High debt increases risk")

    if data['credit_util'] > 0.7:
        explanation.append("High credit usage")

    if data['savings'] <= 5000:
        explanation.append("Low savings buffer")

    if data['spending'] / data['income'] > 0.8:
        explanation.append("High spending relative to income")

    if data['investments'] < 2:
        explanation.append("Low diversification")

    if not explanation:
        explanation.append("Strong financial profile")

    # 💡 Advice
    advice = []

    if data['debt'] > 20000:
        advice.append("Reduce outstanding debt")

    if data['credit_util'] > 0.7:
        advice.append("Lower credit usage below 30%")

    if data['savings'] < 5000:
        advice.append("Build emergency fund")

    if data['investments'] < 2:
        advice.append("Diversify investments")

    if data['income'] > data['spending']:
        advice.append("Invest surplus income")

    if not advice:
        advice.append("Maintain current strategy")

    # 📊 Risk breakdown
    breakdown = {
        "debt_risk": min(data['debt'] / 50000 * 100, 100),
        "credit_risk": data['credit_util'] * 100,
        "savings_risk": max(0, 100 - (data['savings'] / 20000 * 100))
    }

    return jsonify({
        "risk": prediction,
        "score": score,
        "probabilities": prob_dict,
        "explanation": " | ".join(explanation),
        "advice": advice,
        "breakdown": breakdown
    })

if __name__ == "__main__":
    app.run(debug=True)
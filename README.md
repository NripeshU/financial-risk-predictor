# 📊 AI Financial Risk Dashboard

An AI-powered financial risk analysis tool that predicts risk levels using machine learning and provides actionable financial insights.

---

## 🚀 Features

- 🤖 Machine Learning Model (Random Forest)
- 🎯 Risk Classification (Low / Medium / High)
- 📈 Probability-Based Scoring (0–100)
- 🧠 Explainable AI (key risk factors)
- 💡 Personalized Financial Advice
- 📊 Interactive Charts (Chart.js)
  - Risk breakdown (bar chart)
  - Risk probability (pie chart)

---

## 🛠️ Tech Stack

- Backend: Python (Flask)
- ML: scikit-learn, NumPy
- Frontend: HTML, CSS, JavaScript
- Charts: Chart.js

---

## ⚙️ How It Works

1. User inputs financial data  
2. Model predicts risk probabilities  
3. System generates:
   - Risk level  
   - Score (0–100)  
   - Explanation  
   - Financial advice  
4. Results displayed with charts  

---

## 🧪 Example Input
Income: 80000
Spending: 70000
Savings: 4000
Debt: 22000
Credit Utilization: 0.75
Investments: 1

---

## ▶️ Run Locally

```bash
pip install flask flask-cors scikit-learn numpy
python app.py

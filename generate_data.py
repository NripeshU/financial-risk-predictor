import pandas as pd
import random

data = []

for _ in range(1000):
    income = random.randint(30000, 150000)
    spending = random.randint(20000, income)
    savings = income - spending
    debt = random.randint(0, 50000)
    credit_util = round(random.uniform(0.1, 0.95), 2)
    investments = random.randint(0, 10)

    if debt > 20000 or credit_util > 0.7 or savings < 5000:
        risk = "high"
    elif savings > 15000 and debt < 10000:
        risk = "low"
    else:
        risk = "medium"

    data.append([
        income, spending, savings,
        debt, credit_util, investments, risk
    ])

df = pd.DataFrame(data, columns=[
    "income", "spending", "savings",
    "debt", "credit_util", "investments", "risk"
])

df.to_csv("finance_data.csv", index=False)

print("Dataset created!")
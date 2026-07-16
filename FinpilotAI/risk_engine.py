import numpy as np


def calculate_risk(features, persona):

    expense_ratio = features["Expense Ratio"]
    savings_rate = features["Savings Rate"]

    income_volatility = features.get("IncomeVolatility", 0)
    expense_volatility = features.get("ExpenseVolatility", 0)

    # ----------------------------
    # Normalize values
    # ----------------------------

    expense_ratio = min(expense_ratio, 2)

    savings_penalty = max(0, -savings_rate)

    income_volatility = min(income_volatility / 10000, 2)

    expense_volatility = min(expense_volatility / 10000, 2)

    # ----------------------------
    # Weighted Risk Score
    # ----------------------------

    risk = (
        expense_ratio * 35
        + savings_penalty * 20
        + income_volatility * 20
        + expense_volatility * 15
    )

    # ----------------------------
    # Persona Weight
    # ----------------------------

    persona_weight = {
        "Lifestyle Spender": 10,
        "Impulse Buyer": 8,
        "Balanced Spender": 3,
        "Investor": -5,
        "Saver": -8
    }

    risk += persona_weight.get(persona, 5)

    risk = max(0, min(100, risk))

    return round(risk)
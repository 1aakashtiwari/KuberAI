import pandas as pd


def generate_recommendation(features, persona, df=None):
    recommendations = []

    # -------------------------------------------------
    # Basic Financial Health
    # -------------------------------------------------

    if features["Savings Rate"] < 0.20:
        recommendations.append(
            "Increase your monthly savings rate."
        )

    if features["Expense Ratio"] > 0.80:
        recommendations.append(
            "Your expenses are consuming most of your income."
        )

    # -------------------------------------------------
    # Persona-Based Recommendation
    # -------------------------------------------------

    if persona == "Lifestyle Spender":

        recommendations.append(
            "Focus on reducing lifestyle expenses before increasing investments."
        )

    elif persona == "Aggressive Investor":

        recommendations.append(
            "Maintain your investment discipline while building an emergency fund."
        )

    elif persona == "Balanced Saver":

        recommendations.append(
            "You're maintaining a healthy balance between spending and saving."
        )

    # -------------------------------------------------
    # AI Category Analysis
    # -------------------------------------------------

    if df is not None:

        expense_df = df[df["Type"] == "Expense"]

        category_spend = (
            expense_df
            .groupby("Category")["Amount"]
            .sum()
            .sort_values(ascending=False)
        )

        total_expense = category_spend.sum()

        top_categories = category_spend.head(3)

        for category, amount in top_categories.items():

            percentage = amount / total_expense * 100

            recommendations.append(
                f"{category} accounts for {percentage:.1f}% of your total spending."
            )

        # --------------------------
        # Personalized Suggestions
        # --------------------------

        if "Shopping" in category_spend.index:

            shopping = category_spend["Shopping"]

            if shopping > total_expense * 0.10:

                recommendations.append(
                    "Reducing Shopping by ₹2,000/month could significantly improve your financial health."
                )

        if "Entertainment" in category_spend.index:

            entertainment = category_spend["Entertainment"]

            if entertainment > total_expense * 0.08:

                recommendations.append(
                    "Entertainment spending is relatively high. Consider reducing it by ₹1,000–₹2,000/month."
                )

        if "Food & Drink" in category_spend.index:

            food = category_spend["Food & Drink"]

            if food > total_expense * 0.12:

                recommendations.append(
                    "Review Food & Drink expenses. Small weekly reductions can create meaningful monthly savings."
                )

        biggest = category_spend.idxmax()

        recommendations.append(
            f"Your highest spending category is **{biggest}**. Optimizing this category will have the greatest impact."
        )

    return recommendations

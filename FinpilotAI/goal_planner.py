def create_goal_plan(
    goal_name,
    goal_amount,
    months,
    current_savings,
    monthly_income,
    monthly_expense
):
    """
    Generate a financial plan for a savings goal.
    """

    monthly_surplus = monthly_income - monthly_expense

    remaining_amount = max(
        goal_amount - current_savings,
        0
    )

    monthly_required = (
        remaining_amount / months
        if months > 0
        else remaining_amount
    )

    if monthly_surplus <= 0:
        probability = 5

    else:
        ratio = monthly_surplus / monthly_required

        probability = min(
            100,
            max(0, ratio * 100)
        )

    if probability >= 90:
        status = "🟢 Highly Achievable"

    elif probability >= 70:
        status = "🟡 Achievable"

    elif probability >= 40:
        status = "🟠 Challenging"

    else:
        status = "🔴 Not Achievable"

    suggestions = []

    if monthly_surplus < monthly_required:

        gap = monthly_required - monthly_surplus

        suggestions.append(
            f"Increase monthly savings by ₹{gap:,.0f}"
        )

        suggestions.append(
            "Reduce discretionary spending (shopping & entertainment)."
        )

        suggestions.append(
            "Look for additional income or freelance opportunities."
        )

    else:

        suggestions.append(
            "You are on track to achieve this goal."
        )

        suggestions.append(
            "Continue investing your monthly surplus consistently."
        )

    return {
        "Goal": goal_name,
        "Remaining Amount": remaining_amount,
        "Monthly Required": monthly_required,
        "Monthly Surplus": monthly_surplus,
        "Probability": round(probability),
        "Status": status,
        "Suggestions": suggestions
    }
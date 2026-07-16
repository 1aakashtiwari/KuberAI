def simulate_finances(
    income,
    expense,
    shopping_reduction,
    entertainment_reduction,
    rent_increase,
    salary_increase,
    sip_increase,
):
    """
    Simulate the user's finances after changing spending habits.

    Parameters
    ----------
    income : float
        Current total income.

    expense : float
        Current total expense.

    shopping_reduction : float
        Monthly reduction in shopping.

    entertainment_reduction : float
        Monthly reduction in entertainment.

    rent_increase : float
        Additional monthly rent.

    salary_increase : float
        Increase in monthly salary.

    sip_increase : float
        Extra monthly SIP investment.

    Returns
    -------
    dict
        Dictionary containing projected financial values.
    """

    # -------------------------------
    # Updated Income
    # -------------------------------

    new_income = income + salary_increase

    # -------------------------------
    # Updated Expense
    # -------------------------------

    new_expense = (
        expense
        - shopping_reduction
        - entertainment_reduction
        + rent_increase
        + sip_increase
    )

    # Prevent negative expenses

    new_expense = max(new_expense, 0)

    # -------------------------------
    # Savings
    # -------------------------------

    savings = new_income - new_expense

    savings_rate = (
        savings / new_income
        if new_income > 0
        else 0
    )

    expense_ratio = (
        new_expense / new_income
        if new_income > 0
        else 0
    )

    # -------------------------------
    # Return Simulation
    # -------------------------------

    return {

        "Income": round(new_income, 2),

        "Expense": round(new_expense, 2),

        "Savings": round(savings, 2),

        "Savings Rate": round(savings_rate, 3),

        "Expense Ratio": round(expense_ratio, 3),

        "Shopping Reduction": shopping_reduction,

        "Entertainment Reduction": entertainment_reduction,

        "Rent Increase": rent_increase,

        "Salary Increase": salary_increase,

        "SIP Increase": sip_increase

    }
import pandas as pd


# --------------------------------------------------
# Overall Financial Features
# --------------------------------------------------

def generate_features(df):
    """
    Generate overall financial features from transaction data.
    """

    income_df = df[df["Type"] == "Income"]
    expense_df = df[df["Type"] == "Expense"]

    income = income_df["Amount"].sum()
    expense = expense_df["Amount"].sum()

    savings = income - expense

    savings_rate = savings / income if income > 0 else 0
    expense_ratio = expense / income if income > 0 else 0

    average_transaction = df["Amount"].mean()

    total_transactions = len(df)

    category_diversity = expense_df["Category"].nunique()

    income_volatility = (
        income_df["Amount"].std()
        if len(income_df) > 1
        else 0
    )

    expense_volatility = (
        expense_df["Amount"].std()
        if len(expense_df) > 1
        else 0
    )

    features = {

        "Income": income,

        "Expense": expense,

        "Savings": savings,

        "Savings Rate": round(savings_rate, 3),

        "Expense Ratio": round(expense_ratio, 3),

        "Average Transaction": round(average_transaction, 2),

        "Total Transactions": total_transactions,

        "Category Diversity": category_diversity,

        "IncomeVolatility": round(income_volatility, 2),

        "ExpenseVolatility": round(expense_volatility, 2),

        "MonthlyIncome": income,

        "MonthlyExpense": expense

    }

    return features


# --------------------------------------------------
# Monthly Feature Matrix
# --------------------------------------------------

def build_monthly_feature_matrix(df):
    """
    Build monthly financial feature matrix
    for clustering and persona detection.
    """

    df = df.copy()

    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    rows = []

    for month in sorted(df["Month"].unique()):

        temp = df[df["Month"] == month]

        income = temp[temp["Type"] == "Income"]["Amount"].sum()

        expense = temp[temp["Type"] == "Expense"]["Amount"].sum()

        savings = income - expense

        savings_rate = savings / income if income > 0 else 0

        expense_ratio = expense / income if income > 0 else 0

        rows.append({

            "Month": month,

            "Income": income,

            "Expense": expense,

            "Savings": savings,

            "SavingsRate": savings_rate,

            "ExpenseRatio": expense_ratio,

            "AverageTransaction": temp["Amount"].mean(),

            "CategoryDiversity": temp["Category"].nunique()

        })

    monthly_df = pd.DataFrame(rows)

    # -----------------------------
    # Time-Series Features
    # -----------------------------

    monthly_df["IncomeGrowth"] = (
        monthly_df["Income"]
        .pct_change()
        .fillna(0)
    )

    monthly_df["ExpenseGrowth"] = (
        monthly_df["Expense"]
        .pct_change()
        .fillna(0)
    )

    monthly_df["CashFlow"] = monthly_df["Savings"]

    monthly_df["ExpenseVolatility"] = (
        monthly_df["Expense"]
        .rolling(window=3, min_periods=1)
        .std()
        .fillna(0)
    )

    monthly_df["IncomeVolatility"] = (
        monthly_df["Income"]
        .rolling(window=3, min_periods=1)
        .std()
        .fillna(0)
    )

    return monthly_df
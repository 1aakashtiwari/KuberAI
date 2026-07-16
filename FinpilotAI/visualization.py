import plotly.express as px


def expense_pie(df):
    expense_df = df[df["Type"] == "Expense"]

    fig = px.pie(
        expense_df,
        names="Category",
        values="Amount",
        hole=0.45,
        title="Expense Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    return fig


def monthly_trend(df):

    monthly = (
        df.groupby(
            [df["Date"].dt.to_period("M"), "Type"]
        )["Amount"]
        .sum()
        .reset_index()
    )

    monthly["Date"] = monthly["Date"].astype(str)

    fig = px.line(
        monthly,
        x="Date",
        y="Amount",
        color="Type",
        markers=True,
        title="Monthly Income vs Expense"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    return fig


def category_bar(df):

    expense = df[df["Type"] == "Expense"]

    category = (
        expense.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig = px.bar(
        category,
        x="Category",
        y="Amount",
        title="Top Spending Categories"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    return fig
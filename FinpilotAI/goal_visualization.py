import pandas as pd
import plotly.express as px


def goal_projection(plan):

    months = []

    savings = []

    current = 0

    monthly = plan["Monthly Surplus"]

    for i in range(1, 13):

        current += monthly

        months.append(f"Month {i}")

        savings.append(current)

    df = pd.DataFrame({
        "Month": months,
        "Projected Savings": savings
    })

    fig = px.line(
        df,
        x="Month",
        y="Projected Savings",
        markers=True,
        title="Goal Progress Projection"
    )

    fig.add_hline(
        y=plan["Remaining Amount"],
        line_dash="dash",
        annotation_text="Target"
    )

    return fig

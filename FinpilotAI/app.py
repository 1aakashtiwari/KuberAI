import streamlit as st
from simulator import simulate_finances
from goal_planner import create_goal_plan
from preprocessing import load_data
from goal_visualization import goal_projection
from feature_engineering import (
    generate_features,
    build_monthly_feature_matrix
)

from persona import build_personas

from persona_labels import (
    assign_persona_labels,
    get_dominant_persona
)

from risk_engine import calculate_risk

from score import calculate_health_score

from recommendation import generate_recommendation

from visualization import (
    expense_pie,
    monthly_trend,
    category_bar
)

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="KuberAI",
    page_icon="🪙",
    layout="wide"
)
# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🪙 KuberAI")

st.sidebar.markdown("---")

st.sidebar.success("Your Intelligent Financial Companion")

st.sidebar.markdown("### Modules")

st.sidebar.write("🏠 Dashboard")
st.sidebar.write("🧠 Persona Engine")
st.sidebar.write("⚠ Risk Engine")
st.sidebar.write("💯 Health Score")
st.sidebar.write("🤖 AI Advisor")
st.sidebar.write("📈 Analytics")
st.sidebar.write("📄 Dataset")

# =====================================================
# TITLE
# =====================================================

st.title("🪙 KuberAI")

st.subheader("Predict • Plan • Prosper")
st.info(
    "🧠 KuberAI analyzes your financial behavior, predicts future outcomes, and helps you make smarter financial decisions through AI-powered insights."
)
# =====================================================
# LOAD DATA
# =====================================================

df = load_data("data/Personal_Finance_Dataset.csv")

# =====================================================
# AI PIPELINE
# =====================================================

features = generate_features(df)

monthly_features = build_monthly_feature_matrix(df)

persona_df, model = build_personas(monthly_features)

persona_df = assign_persona_labels(persona_df)

dominant_persona = get_dominant_persona(persona_df)

risk = calculate_risk(
    features,
    dominant_persona
)

health_score = calculate_health_score(risk)

recommendations = generate_recommendation(
    features,
    dominant_persona,
    df
)


# =====================================================
# BASIC METRICS
# =====================================================

income = df[df["Type"] == "Income"]["Amount"].sum()

expense = df[df["Type"] == "Expense"]["Amount"].sum()

savings = income - expense

transactions = len(df)

# =====================================================
# KPI CARDS
# =====================================================

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💵 Total Income",
        f"₹{income:,.2f}"
    )

with col2:
    st.metric(
        "💸 Total Expense",
        f"₹{expense:,.2f}"
    )

with col3:
    st.metric(
        "💰 Savings",
        f"₹{savings:,.2f}"
    )

with col4:
    st.metric(
        "🧠 Persona",
        dominant_persona
    )

# =====================================================
# HEALTH & RISK
# =====================================================

st.divider()

left, right = st.columns(2)

with left:

    st.subheader("💯 Financial Health")

    if health_score >= 80:

        st.success(f"{health_score}/100")

    elif health_score >= 60:

        st.warning(f"{health_score}/100")

    else:

        st.error(f"{health_score}/100")

with right:

    st.subheader("⚠ Financial Risk")

    if risk < 30:

        st.success(f"{risk}/100")

    elif risk < 70:

        st.warning(f"{risk}/100")

    else:

        st.error(f"{risk}/100")

# =====================================================
# AI ADVISOR
# =====================================================

st.divider()

st.subheader("🤖 AI Financial Advisor")

for recommendation in recommendations:

    st.info(recommendation)
st.divider()

st.header("🧪 What-If Simulator")

col1, col2 = st.columns(2)

# ------------------------
# LEFT COLUMN
# ------------------------

with col1:
    salary_increase = st.slider(
        "Monthly Salary Increase",
        0,
        50000,
        0,
        1000
    )
    shopping_cut = st.slider(
        "Reduce Shopping",
        0,
        20000,
        0,
        500
    )

    entertainment_cut = st.slider(
        "Reduce Entertainment",
        0,
        10000,
        0,
        500
    )

    rent_increase = st.slider(
        "Rent Increase",
        0,
        10000,
        0,
        500
    )

    sip_increase = st.slider(
        "Increase SIP",
        0,
        20000,
        0,
        500
    )

# ------------------------
# CALCULATE SIMULATION
# ------------------------

simulation = simulate_finances(
    income,
    expense,
    shopping_cut,
    entertainment_cut,
    rent_increase,
    salary_increase,
    sip_increase
)
# -----------------------------------
# Build simulated feature dictionary
# -----------------------------------

sim_features = features.copy()

sim_features["Income"] = simulation["Income"]

sim_features["Expense"] = simulation["Expense"]

sim_features["Savings"] = simulation["Savings"]

sim_features["Savings Rate"] = simulation["Savings Rate"]

sim_features["Expense Ratio"] = simulation["Expense Ratio"]

# -----------------------------------
# Recalculate AI pipeline
# -----------------------------------

projected_risk = calculate_risk(
    sim_features,
    dominant_persona
)

projected_health = calculate_health_score(
    projected_risk
)

projected_advice = generate_recommendation(
    sim_features,
    dominant_persona
)
# ------------------------
# RIGHT COLUMN
# ------------------------

with col2:

    st.metric(
        "💵 New Income",
        f"₹{simulation['Income']:,.0f}",
        delta=f"₹{simulation['Income']-income:,.0f}"
    )

    st.metric(
        "💸 New Expense",
        f"₹{simulation['Expense']:,.0f}",
        delta=f"₹{simulation['Expense']-expense:,.0f}"
    )

    st.metric(
        "💰 Projected Savings",
        f"₹{simulation['Savings']:,.0f}",
        delta=f"₹{simulation['Savings']-savings:,.0f}"
    )

    st.metric(
        "💯 Projected Health",
        f"{projected_health}/100"
    )

    st.metric(
        "⚠ Projected Risk",
        f"{projected_risk}/100"
    )
    st.metric(
        "🧠 Predicted Persona",
        dominant_persona
    )
st.subheader("🤖 AI Prediction")

for tip in projected_advice:
    st.success(tip)
# =====================================================
# VISUALIZATION
# =====================================================

st.divider()

st.subheader("📊 Expense Distribution")

st.plotly_chart(
    expense_pie(df),
    use_container_width=True
)

# =====================================================
# TWO CHARTS
# =====================================================

left, right = st.columns(2)

with left:

    st.subheader("📈 Monthly Income vs Expense")

    st.plotly_chart(
        monthly_trend(df),
        use_container_width=True
    )

with right:

    st.subheader("🏷 Top Spending Categories")

    st.plotly_chart(
        category_bar(df),
        use_container_width=True
    )

# =====================================================
# GOAL PLANNER
# =====================================================

st.divider()

st.header("🎯 AI Goal Planner")

left, right = st.columns(2)

with left:

    goal_name = st.text_input(
        "Goal Name",
        placeholder="MacBook Air M4"
    )

    goal_amount = st.number_input(
        "Goal Amount (₹)",
        min_value=1000,
        value=100000,
        step=1000
    )

    months = st.slider(
        "Target Months",
        1,
        60,
        12
    )

    current_savings = st.number_input(
        "Current Savings (₹)",
        min_value=0,
        value=0,
        step=1000
    )

    generate_plan = st.button(
        "🚀 Generate AI Plan"
    )
if generate_plan:
    avg_income = monthly_features["Income"].tail(3).mean()
    avg_expense = monthly_features["Expense"].tail(3).mean()

    plan = create_goal_plan(
        goal_name,
        goal_amount,
        months,
        current_savings,
        avg_income,
        avg_expense
    )
    with right:

        st.subheader("📈 Goal Analysis")

        st.metric(
            "Remaining Amount",
            f"₹{plan['Remaining Amount']:,.0f}"
        )

        st.metric(
            "Monthly Saving Required",
            f"₹{plan['Monthly Required']:,.0f}"
        )

        st.metric(
            "Current Saving Capacity",
            f"₹{plan['Monthly Surplus']:,.0f}"
        )

        probability = plan["Probability"]

        if probability >= 90:

            st.success(
                f"🎯 Success Probability : {probability}%"
            )

        elif probability >= 70:

            st.warning(
                f"🎯 Success Probability : {probability}%"
            )

        else:

            st.error(
                f"🎯 Success Probability : {probability}%"
            )

        st.write("### Status")

        st.info(plan["Status"])

        # -------------------------
        # Goal Progress
        # -------------------------

        st.write("### 📊 Goal Progress")

        progress = current_savings / goal_amount

        st.progress(min(progress, 1.0))

        st.write(f"Goal Completed: {progress * 100:.1f}%")

        # -------------------------
        # AI Suggestions
        # -------------------------

        st.write("### 🤖 AI Suggestions")

        for suggestion in plan["Suggestions"]:
            st.success(suggestion)
        st.write("### 📈 Goal Timeline")

        st.plotly_chart(
            goal_projection(plan),
            width="stretch"
        )
# =====================================================
# FEATURE SUMMARY
# =====================================================

st.divider()

st.subheader("📊 Engineered Financial Features")

feature_col1, feature_col2 = st.columns(2)

with feature_col1:

    st.metric(
        "Savings Rate",
        f"{features['Savings Rate']:.2f}"
    )

    st.metric(
        "Expense Ratio",
        f"{features['Expense Ratio']:.2f}"
    )

    st.metric(
        "Average Transaction",
        f"₹{features['Average Transaction']:,.2f}"
    )

with feature_col2:

    st.metric(
        "Category Diversity",
        features["Category Diversity"]
    )

    st.metric(
        "Total Transactions",
        features["Total Transactions"]
    )

    st.metric(
        "Net Savings",
        f"₹{features['Savings']:,.2f}"
    )

# =====================================================
# RAW FEATURES
# =====================================================

with st.expander("⚙ View All Engineered Features"):

    st.json(features)

# =====================================================
# MONTHLY FEATURE MATRIX
# =====================================================

with st.expander("📈 Monthly Feature Matrix"):

    st.dataframe(monthly_features)

# =====================================================
# PERSONA HISTORY
# =====================================================

with st.expander("🧠 Monthly Persona Analysis"):

    st.dataframe(persona_df)

# =====================================================
# RAW DATASET
# =====================================================

with st.expander("📄 View Raw Dataset"):

    st.dataframe(df)

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "KuberAI | AI-Powered Financial Intelligence Platform | Version 1.0"
)
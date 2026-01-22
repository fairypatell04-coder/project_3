import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Data Analysis Portfolio", layout="wide")

st.title("📊 Data Analysis Portfolio Dashboard")
st.markdown("### End-to-End Analytics Projects Across Multiple Domains")

# Sidebar Navigation
project = st.sidebar.selectbox(
    "Select Project",
    [
        "Business Sales Analysis",
        "Healthcare Analysis",
        "Sports Analytics",
        "Financial Analysis",
        "E-commerce Analysis"
    ]
)

# -----------------------------
# BUSINESS SALES ANALYSIS
# -----------------------------
if project == "Business Sales Analysis":
    st.header("📈 Business Sales Analysis")

    df = pd.read_csv("01_business_sales_analysis/data/sales.csv")

    category = st.multiselect(
        "Select Category",
        df["Category"].unique(),
        default=df["Category"].unique()
    )

    df = df[df["Category"].isin(category)]

    sales_by_category = df.groupby("Category")["Sales"].sum().reset_index()

    fig, ax = plt.subplots()
    sns.barplot(data=sales_by_category, x="Category", y="Sales", ax=ax)
    ax.set_title("Total Sales by Category")
    st.pyplot(fig)

    st.success("🔍 Insight: Certain categories dominate revenue contribution.")

# -----------------------------
# HEALTHCARE ANALYSIS
# -----------------------------
elif project == "Healthcare Analysis":
    st.header("🏥 Healthcare Data Analysis")

    df = pd.read_csv("02_healthcare_analysis/data/patient_data.csv")

    age_range = st.slider(
        "Select Age Range",
        int(df["age"].min()),
        int(df["age"].max()),
        (20, 60)
    )

    df = df[(df["age"] >= age_range[0]) & (df["age"] <= age_range[1])]

    fig, ax = plt.subplots()
    sns.histplot(df["age"], bins=20, kde=True, ax=ax)
    ax.set_title("Age Distribution")
    st.pyplot(fig)

    charges_by_region = df.groupby("region")["charges"].mean().reset_index()
    st.bar_chart(charges_by_region.set_index("region"))

    st.success("🔍 Insight: Smoking and age significantly increase healthcare costs.")

# -----------------------------
# SPORTS ANALYTICS
# -----------------------------
elif project == "Sports Analytics":
    st.header("🏀 Sports Analytics")

    df = pd.read_csv("03_sports_analytics/data/player_stats.csv")

    player = st.multiselect(
        "Select Player",
        df["Player"].unique(),
        default=df["Player"].unique()[:5]
    )

    df = df[df["Player"].isin(player)]

    fig, ax = plt.subplots()
    sns.barplot(data=df, x="Player", y="PTS", ax=ax)
    ax.set_title("Points by Player")
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.success("🔍 Insight: Consistent high scorers heavily influence match outcomes.")

# -----------------------------
# FINANCIAL ANALYSIS
# -----------------------------
elif project == "Financial Analysis":
    st.header("💰 Financial Market Analysis")

    df = pd.read_csv("04_financial_analysis/data/financials.csv")

    source = st.multiselect(
        "Select Source",
        df["source"].unique(),
        default=df["source"].unique()
    )

    df = df[df["source"].isin(source)]

    st.dataframe(df[["headline", "source", "related"]].head(10))

    st.success("🔍 Insight: Company-specific news strongly impacts investor sentiment.")

# -----------------------------
# E-COMMERCE ANALYSIS
# -----------------------------
elif project == "E-commerce Analysis":
    st.header("🛒 E-commerce Analytics")

    df = pd.read_csv("05_ecommerce_analysis/data/ecommerce_orders.csv")

    category = st.multiselect(
        "Select Category",
        df["Category"].unique(),
        default=df["Category"].unique()
    )

    df = df[df["Category"].isin(category)]

    revenue = df.groupby("Category")["Final_Price(Rs.)"].sum().reset_index()

    fig, ax = plt.subplots()
    sns.barplot(data=revenue, x="Category", y="Final_Price(Rs.)", ax=ax)
    ax.set_title("Revenue by Category")
    st.pyplot(fig)

    st.success("🔍 Insight: Discounts drive volume but reduce net margins.")

# Footer
st.markdown("---")
st.caption("📌 Built with Streamlit | Pandas | Seaborn | Matplotlib")

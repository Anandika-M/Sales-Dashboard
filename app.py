import pandas as pd
import plotly.express as px
import streamlit as st

# ── Page config 
st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Revenue Analytics Dashboard")
st.markdown("---")

# ── Load data 
@st.cache_data
def load_data():
    df = pd.read_csv("data.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
    df["Year"] = df["Order Date"].dt.year
    df["Quarter"] = df["Order Date"].dt.to_period("Q").astype(str)
    return df

df = load_data()

# ── Sidebar filters 
st.sidebar.header("Filters")
years = sorted(df["Year"].unique())
selected_year = st.sidebar.multiselect("Year", years, default=years)

regions = sorted(df["Region"].unique())
selected_region = st.sidebar.multiselect("Region", regions, default=regions)

segments = sorted(df["Segment"].unique())
selected_segment = st.sidebar.multiselect("Segment", segments, default=segments)

filtered = df[
    df["Year"].isin(selected_year) &
    df["Region"].isin(selected_region) &
    df["Segment"].isin(selected_segment)
]

# ── KPI Cards 
st.subheader("Key Metrics")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales",     f"${filtered['Sales'].sum():,.0f}")
k2.metric("Total Orders",    f"{filtered['Order ID'].nunique():,}")
k3.metric("Customers",       f"{filtered['Customer ID'].nunique():,}")
k4.metric("Avg Order Value", f"${filtered.groupby('Order ID')['Sales'].sum().mean():,.0f}")

st.markdown("---")

# ── Row 1: Monthly Trend + Region Bar 
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Sales Trend")
    monthly = filtered.groupby("Month")["Sales"].sum().reset_index()
    fig1 = px.line(monthly, x="Month", y="Sales", markers=True,
                   labels={"Sales": "Sales ($)", "Month": ""},
                   color_discrete_sequence=["#636EFA"])
    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Sales by Region")
    region_sales = filtered.groupby("Region")["Sales"].sum().reset_index().sort_values("Sales", ascending=False)
    fig2 = px.bar(region_sales, x="Region", y="Sales",
                  color="Region", labels={"Sales": "Sales ($)"},
                  color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2: Category Pie + Top 10 Products 
col3, col4 = st.columns(2)

with col3:
    st.subheader("Sales by Category")
    cat_sales = filtered.groupby("Category")["Sales"].sum().reset_index()
    fig3 = px.pie(cat_sales, names="Category", values="Sales", hole=0.4,
                  color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("Top 10 Products by Sales")
    top_products = (filtered.groupby("Product Name")["Sales"]
                    .sum().reset_index()
                    .sort_values("Sales", ascending=False)
                    .head(10))
    top_products["Product Name"] = top_products["Product Name"].str[:35] + "..."
    fig4 = px.bar(top_products, x="Sales", y="Product Name", orientation="h",
                  color="Sales", color_continuous_scale="Blues",
                  labels={"Sales": "Sales ($)", "Product Name": ""})
    fig4.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig4, use_container_width=True)

# ── Row 3: Segment Breakdown + Sub-Category 
col5, col6 = st.columns(2)

with col5:
    st.subheader("Sales by Customer Segment")
    seg_sales = filtered.groupby("Segment")["Sales"].sum().reset_index()
    fig5 = px.pie(seg_sales, names="Segment", values="Sales",
                  color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    st.subheader("Sales by Sub-Category")
    subcat = (filtered.groupby("Sub-Category")["Sales"]
              .sum().reset_index()
              .sort_values("Sales", ascending=False))
    fig6 = px.bar(subcat, x="Sub-Category", y="Sales",
                  color="Sales", color_continuous_scale="Teal",
                  labels={"Sales": "Sales ($)"})
    fig6.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig6, use_container_width=True)

# ── Row 4: YoY Growth 
st.subheader("Year-over-Year Sales Growth")
yoy = filtered.groupby("Year")["Sales"].sum().reset_index()
yoy["YoY Growth (%)"] = yoy["Sales"].pct_change() * 100
fig7 = px.bar(yoy, x="Year", y="Sales", text=yoy["YoY Growth (%)"].apply(
              lambda x: f"{x:+.1f}%" if pd.notna(x) else ""),
              color_discrete_sequence=["#00CC96"])
fig7.update_traces(textposition="outside")
st.plotly_chart(fig7, use_container_width=True)

# ── Insights 
st.markdown("---")
st.subheader("Key Insights")
top_region = region_sales.iloc[0]["Region"]
top_cat    = cat_sales.sort_values("Sales", ascending=False).iloc[0]["Category"]
top_seg    = seg_sales.sort_values("Sales", ascending=False).iloc[0]["Segment"]

st.markdown(f"""
- **{top_region}** is the highest revenue-generating region.
- **{top_cat}** leads all product categories in total sales.
- **{top_seg}** customers contribute the most to overall revenue.
""")

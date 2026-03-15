# Sales Revenue Analytics Dashboard

An interactive sales analytics dashboard built with Python and Streamlit, using the Superstore Sales dataset.

## Project Structure

```
sales-dashboard/
├── app.py
├── train.csv
├── requirements.txt
└── README.md
```

## Setup and Installation

1. Clone the repository
   ```bash
   git clone https://github.com/Anandika-M/sales-dashboard.git
   cd sales-dashboard
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the dashboard
   ```bash
   streamlit run app.py
   ```

## Features

- **Key Metrics** - Total sales, total orders, unique customers, and average order value
- **Monthly Sales Trend** - Line chart tracking revenue over time
- **Sales by Region** - Bar chart comparing performance across regions
- **Sales by Category** - Donut chart showing category-wise revenue split
- **Top 10 Products** - Horizontal bar chart of best-selling products
- **Customer Segment Analysis** - Pie chart of revenue by segment
- **Sub-Category Breakdown** - Bar chart across all product sub-categories
- **Year-over-Year Growth** - Annual sales with growth percentage labels
- **Sidebar Filters** - Filter all charts by year, region, and customer segment

## Dataset

The dataset contains 9,800 records of US retail sales orders with the following columns: Order ID, Order Date, Ship Date, Ship Mode, Customer ID, Customer Name, Segment, Region, Category, Sub-Category, Product Name, and Sales.

## Key Insights

- The West and East regions consistently drive the highest revenue.
- Technology is the top-performing category by total sales.
- Consumer segment accounts for the largest share of overall revenue.

## Tech Stack

- **Python** - Core language
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive charts and visualizations
- **Streamlit** - Dashboard UI and deployment

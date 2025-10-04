# Presenting the sales data analysis for the last year.
# This script aims to identify patterns and generate insights that can improve a retail company's performance.
# The data is stored in an SQLite database, manipulated and analyzed with Pandas,
# and visualized with Matplotlib and Seaborn.

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# --- Initial Configurations ---
DB_NAME = 'sales_data.db'
TABLE_NAME = 'sales'

# Set default style for plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6) # Standard figure size

# --- Function to Connect to the Database ---
def connect_db(db_name):
    """
    Establishes a connection to the SQLite database.
    Creates the database if it does not exist.
    """
    try:
        conn = sqlite3.connect(db_name)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to the database: {e}")
        return None

# --- Function to Create Table ---
def create_table(conn):
    """
    Creates the sales table if it does not exist.
    """
    cursor = conn.cursor()
    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        sale_date DATE,
        product TEXT,
        category TEXT,
        sale_value REAL
    )
    ''')
    conn.commit()
    print(f"Table '{TABLE_NAME}' checked/created successfully.")

# --- Function to Insert Data (with check to prevent duplication on repeated runs) ---
def insert_sample_data(conn):
    """
    Inserts sample data into the sales table, if the table is empty.
    """
    cursor = conn.cursor()
    # Check if the table already contains data
    cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
    if cursor.fetchone()[0] == 0:
        cursor.execute(f'''
        INSERT INTO {TABLE_NAME} (sale_date, product, category, sale_value) VALUES
        ('2023-01-01', 'Product A', 'Electronics', 1500.00),
        ('2023-01-05', 'Product B', 'Apparel', 350.00),
        ('2023-02-10', 'Product C', 'Electronics', 1200.00),
        ('2023-03-15', 'Product D', 'Books', 200.00),
        ('2023-03-20', 'Product E', 'Electronics', 800.00),
        ('2023-04-02', 'Product F', 'Apparel', 400.00),
        ('2023-05-05', 'Product G', 'Books', 150.00),
        ('2023-06-10', 'Product H', 'Electronics', 1000.00),
        ('2023-07-20', 'Product I', 'Apparel', 600.00),
        ('2023-08-25', 'Product J', 'Electronics', 700.00),
        ('2023-09-30', 'Product K', 'Books', 300.00),
        ('2023-10-05', 'Product L', 'Apparel', 450.00),
        ('2023-11-15', 'Product M', 'Electronics', 900.00),
        ('2023-12-20', 'Product N', 'Books', 250.00);
        ''')
        conn.commit()
        print("Sample data inserted successfully.")
    else:
        print("Table already contains data. No sample data inserted.")

# --- Step 1: Connect to the database and ensure structure ---
conn = connect_db(DB_NAME)
if conn:
    create_table(conn)
    insert_sample_data(conn) # Inserts data only if the table is empty
else:
    exit("Could not connect to the database. Exiting script.")

# --- Step 2: Explore and prepare the data ---
print("\n--- Loading and Exploring Data ---")
df_sales = pd.read_sql_query(f"SELECT * FROM {TABLE_NAME}", conn)

# Convert 'sale_date' to datetime type
df_sales['sale_date'] = pd.to_datetime(df_sales['sale_date'])

print("\nFirst 5 rows of the DataFrame:")
print(df_sales.head())

print("\nDataFrame Information:")
df_sales.info()

print("\nDescriptive Statistics:")
print(df_sales.describe(include='all')) # REMOVED datetime_is_numeric=True

# Check for missing values (already implicitly done with df.info(), but good to explicitly state)
print("\nMissing values per column:")
print(df_sales.isnull().sum())
# If there were missing values, we could handle them here (e.g., df_sales.dropna(), df_sales.fillna())

# --- Step 3: Data Analysis ---
print("\n--- Data Analysis ---")

# 3.1 Total sales by category
sales_by_category = df_sales.groupby('category')['sale_value'].sum().sort_values(ascending=False)
print("\nTotal Sales by Category:")
print(sales_by_category)

# 3.2 Total sales by product (top 5)
sales_by_product = df_sales.groupby('product')['sale_value'].sum().sort_values(ascending=False)
print("\nTop 5 Products by Revenue:")
print(sales_by_product.head(5))

# 3.3 Analysis of seasonal trends (monthly sales)
df_sales['month_of_sale'] = df_sales['sale_date'].dt.to_period('M')
monthly_sales = df_sales.groupby('month_of_sale')['sale_value'].sum()
print("\nMonthly Sales:")
print(monthly_sales)

# 3.4 Identification of outliers in sales values (using IQR for example)
Q1 = df_sales['sale_value'].quantile(0.25)
Q3 = df_sales['sale_value'].quantile(0.75)
IQR = Q3 - Q1
outliers = df_sales[(df_sales['sale_value'] < (Q1 - 1.5 * IQR)) | (df_sales['sale_value'] > (Q3 + 1.5 * IQR))]
print("\nOutliers in Sale Values (based on IQR):")
if not outliers.empty:
    print(outliers)
else:
    print("No outliers detected with this method.")

# --- Step 4: Data Visualization ---
print("\n--- Data Visualization ---")

# Plot 1: Sales by Category (Barplot)
plt.figure(figsize=(12, 7))
sns.barplot(x=sales_by_category.index, y=sales_by_category.values, palette='viridis')
plt.title('Total Sales Value by Category')
plt.xlabel('Category')
plt.ylabel('Sales Value (R$)') # Assuming R$ for currency, change if needed
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
# An image showing a bar chart with the total sales value by category, using vibrant colors.
# The X-axis represents the categories and the Y-axis represents the sales value in R$.
# The chart title is 'Total Sales Value by Category'.
# X-axis labels are rotated 45 degrees for better readability.

# Plot 2: Monthly Sales (Lineplot)
plt.figure(figsize=(12, 7))
sns.lineplot(x=monthly_sales.index.astype(str), y=monthly_sales.values, marker='o', color='purple')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales (R$)') # Assuming R$ for currency, change if needed
plt.xticks(rotation=45, ha='right')
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
# An image showing a line chart of the monthly sales trend.
# The X-axis represents the months (as strings) and the Y-axis represents the total sales in R$.
# Circle markers are used for each data point. The line is purple.
# The chart title is 'Monthly Sales Trend'.
# X-axis labels are rotated 45 degrees, and a grid is displayed.

# Plot 3: Distribution of Sales Values (Boxplot)
plt.figure(figsize=(12, 7))
sns.boxplot(x='category', y='sale_value', data=df_sales, palette='coolwarm')
plt.title('Distribution of Sales Value by Category')
plt.xlabel('Category')
plt.ylabel('Sale Value (R$)') # Assuming R$ for currency, change if needed
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
# An image showing a box plot of the distribution of sales value by category.
# The X-axis represents the categories and the Y-axis represents the sales value in R$.
# The boxes are colored with a "coolwarm" color palette.
# The chart title is 'Distribution of Sales Value by Category'.
# X-axis labels are rotated 45 degrees.

# Plot 4: Product Revenue (Top N)
top_n = 7 # Configurable
plt.figure(figsize=(12, 8))
sns.barplot(x=sales_by_product.head(top_n).index, y=sales_by_product.head(top_n).values, palette='plasma')
plt.title(f'Top {top_n} Products by Revenue')
plt.xlabel('Product')
plt.ylabel('Total Revenue (R$)') # Assuming R$ for currency, change if needed
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
# An image showing a bar chart of the Top 7 products by revenue.
# The X-axis represents the products and the Y-axis represents the total revenue in R$.
# The bars are colored with a "plasma" color palette.
# The chart title is 'Top 7 Products by Revenue'.
# X-axis labels are rotated 45 degrees.

# --- Step 5: Conclusion and Insight Analysis ---
print("\n--- Conclusion and Insight Analysis ---")

print(f"\nBased on the analysis, the main insights are:")
print(f"1. The highest revenue categories were: {', '.join(sales_by_category.head(2).index)}.")
print(f"2. The product with the highest revenue is: '{sales_by_product.index[0]}'.")
print(f"3. The analysis of monthly sales ({monthly_sales.index[0].strftime('%b/%Y')} - {monthly_sales.index[-1].strftime('%b/%Y')}) reveals peaks and valleys, indicating seasonality. For example, the highest sales months were: {', '.join(monthly_sales.nlargest(2).index.astype(str))}.")

print("\nSuggested Actions for the Company:")
print(" - Focus promotions on high-revenue categories like Electronics during peak sales periods.")
print(" - Evaluate the performance of lower-revenue products to decide on inventory, promotions, or discontinuation.")
print(" - Investigate the reasons behind seasonality (e.g., holidays, events) to optimize campaigns.")
print(" - Implement loyalty programs or personalized offers for consistent selling products.")

print("\nNext Steps for Future Research:")
print(" - Analyze the effect of specific promotions and marketing campaigns on sales results.")
print(" - Conduct customer segmentation to better understand the purchasing behavior of different groups.")
print(" - Develop demand forecasting models to optimize inventory and prevent stockouts or overstocking.")
print(" - Collect additional data (cost, profit margin, customer demographics) for profitability analysis.")

print("\nLimitations of the Current Study:")
print(" - The sample size is limited to one year and a few products/categories.")
print(" - Customer data was not considered, preventing deeper segmentation analysis.")
(" - The absence of cost or margin data prevents direct profitability analysis.")
print("\nContinuous and more granular data collection is recommended for more robust and actionable analyses.")

# --- Close the database connection ---
if conn:
    conn.close()
    print("\nDatabase connection closed.")
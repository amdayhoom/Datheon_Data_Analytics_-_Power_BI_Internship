import os
import pandas as pd
import matplotlib.pyplot as plt  # <--- This line is missing!
import seaborn as sns

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'superstore_sales.csv')

df = pd.read_csv(csv_path)
# ... rest of your code

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
# Join it with the CSV filename
csv_path = os.path.join(script_dir, 'superstore_sales.csv')

# Use the full path
df = pd.read_csv(csv_path)
print("--- Data Info ---")
print(df.info())
print("\n--- Missing Values Before Cleaning ---")
print(df.isnull().sum())

# --- 2. Data Preprocessing ---
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Year-Month'] = df['Order Date'].dt.to_period('M')

print("\n--- Missing Values After Date Conversion ---")
print(df.isnull().sum())

# --- 3. Aggregations ---
# Category analysis
category_sales = (
    df.groupby('Category')[['Sales', 'Profit']]
    .sum()
    .sort_values(by='Sales', ascending=False)
)
print("\n--- Sales & Profit by Category ---")
print(category_sales)

# Region analysis
region_sales = (
    df.groupby('Region')[['Sales', 'Profit']]
    .sum()
    .sort_values(by='Sales', ascending=False)
)
print("\n--- Sales & Profit by Region ---")
print(region_sales)

# Segment analysis
segment_sales = (
    df.groupby('Segment')[['Sales', 'Profit']]
    .sum()
    .sort_values(by='Sales', ascending=False)
)
print("\n--- Sales & Profit by Segment ---")
print(segment_sales)

# --- 4. Visualizations ---

# 4.1 Monthly Sales Velocity
monthly_sales = df.groupby('Year-Month')['Sales'].sum().reset_index()
monthly_sales['Year-Month'] = monthly_sales['Year-Month'].astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
sns.lineplot(data=monthly_sales, x='Year-Month', y='Sales', marker='o', ax=ax)
ax.set_title('Monthly Sales Velocity')
ax.set_xlabel('Year-Month')
ax.set_ylabel('Total Sales')
fig.autofmt_xdate(rotation=90)
plt.tight_layout()
plt.show()

# 4.2 Discount vs Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.5)
plt.title('Discount vs Profit')
plt.xlabel('Discount')
plt.ylabel('Profit')
plt.axhline(0, color='red', linestyle='--')  # Zero-profit reference line
plt.tight_layout()
plt.show()

# 4.3 Average Profit by Discount Level
discount_profit = df.groupby('Discount')['Profit'].mean().reset_index()
print("\n--- Average Profit by Discount Level ---")
print(discount_profit)

# --- 5. Key Insights ---
# 1. Technology is the Most Profitable Category:
#    Leads in total sales ($836,154) and profit ($145,454). Furniture has high sales ($741,999)
#    but low profit ($18,451), indicating pricing or excessive discounting issues.
#
# 2. The "West" Region is the Market Leader:
#    Highest sales ($725,457) and profit ($108,418), followed by "East". "Central" has decent
#    sales ($501,239) but disproportionately low profit ($39,706). "South" ranks lowest.
#
# 3. Consumer Segment Drives the Business:
#    Generates over $1.16 million in sales and $134,119 in profit. Marketing and inventory
#    should heavily prioritize this segment.
#
# 4. Strong Year-End Seasonality:
#    Sales consistently peak in November and December. Prepare inventory and launch
#    promotional campaigns well in advance of Q4.
#
# 5. High Discounts Erode Profitability:
#    Strong negative correlation. Discounts of 20%+ frequently result in losses (below red line).
#    Discounts of 40% and 50% cause severe financial losses. Review discount policy,
#    especially for Furniture and certain regions.
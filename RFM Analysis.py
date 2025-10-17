# -*- coding: utf-8 -*-
"""
RFM Customer Segmentation Project
Created by: Mahjoobe Nazari
Date: 2025-10-11
"""

# --- Step 1: Import Libraries ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Step 2: Load Dataset ---
df = pd.read_excel("C:/Users/P.Andise/Downloads/Online Retail.xlsx")
df.to_csv("C:/Users/P.Andise/Downloads/Online_Retail.csv", index=False)
df = pd.read_csv("C:/Users/P.Andise/Downloads/Online_Retail.csv")

# --- Step 3: Data Cleaning ---
df.dropna(subset=['CustomerID'], inplace=True)          # Remove missing customers
df = df[df['Quantity'] > 0]                             # Remove returns or negative quantities
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']     # Calculate total purchase value
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])   # Ensure datetime format


# --- Visualization Top 10 Best seling Products ---

top_customers = df.groupby('CustomerID')['TotalPrice'].sum().sort_values(ascending=False).head(10)

top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

top_products.plot(kind='barh', figsize=(10,6))
plt.title('Top 10 Best-Selling Products')
plt.xlabel('Quantity Sold')
plt.ylabel('Product')
plt.show()

# --- Step 4: Define Latest Purchase Date ---
latest_date = df['InvoiceDate'].max()

# --- Step 5: Create RFM Table ---
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (latest_date - x.max()).days,   # Recency
    'InvoiceNo': 'nunique',                                  # Frequency
    'TotalPrice': 'sum'                                      # Monetary
}).reset_index()

rfm.rename(columns={
    'InvoiceDate': 'Recency',
    'InvoiceNo': 'Frequency',
    'TotalPrice': 'Monetary'
}, inplace=True)

# --- Step 6: Create R, F, M Scores (1–5 scale) ---
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

# --- Step 7: Combine Scores ---
rfm['RFM_Score'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

# --- Step 8: Segment Customers ---
def segment_customer(row):
    r, f, m = int(row['R_Score']), int(row['F_Score']), int(row['M_Score'])
    
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    elif r >= 4 and f >= 3:
        return 'Loyal Customers'
    elif r >= 3 and f <= 2:
        return 'Potential Loyalists'
    elif r <= 2 and f >= 4:
        return 'At Risk'
    elif r <= 2 and f <= 2:
        return 'Lost Customers'
    else:
        return 'Others'

rfm['RFM_Level'] = rfm.apply(segment_customer, axis=1)

# --- Step 9: Summary Table ---
rfm_summary = rfm.groupby('RFM_Level').agg({
    'Recency': 'mean',
    'Frequency': 'mean',
    'Monetary': 'mean',
    'CustomerID': 'count'
}).rename(columns={'CustomerID': 'Count'}).sort_values(by='Monetary', ascending=False)

print("📊 Customer Segmentation Summary:")
print(rfm_summary)

# --- Step 10: Visualization ---
plt.figure(figsize=(8,5))
rfm['RFM_Level'].value_counts().plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Customer Segmentation based on RFM Analysis')
plt.xlabel('Customer Segment')
plt.ylabel('Number of Customers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ---Step 11: Heatmap RFM Visiolization

plt.figure(figsize=(6,5))
sns.heatmap(rfm[['Recency', 'Frequency', 'Monetary']].corr(), annot=True, cmap='Blues')
plt.title("RFM Feature Correlation")
plt.show()

# --- Save Results ---
rfm.to_csv("C:/Users/P.Andise/tmp/RFM_results.csv", index=False)
print("✅ RFM Analysis completed and results saved to RFM_results.csv")
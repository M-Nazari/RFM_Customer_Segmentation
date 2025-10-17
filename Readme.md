# 🛍️ RFM Customer Segmentation using Python

This project performs **RFM (Recency, Frequency, Monetary)** analysis to segment customers based on their purchasing behavior.  
It helps businesses identify **loyal**, **inactive**, and **potential** customers to optimize marketing strategies.

---

## 📊 Project Overview
This project analyzes the [Online Retail dataset](https://archive.ics.uci.edu/ml/datasets/online+retail) and applies RFM analysis to segment customers.

**RFM model components:**
- **Recency (R):** How recently a customer made a purchase  
- **Frequency (F):** How often they purchase  
- **Monetary (M):** How much money they spend  

---

## 🧩 Workflow
1. Load and clean the dataset  
2. Create a `TotalPrice` column (`Quantity * UnitPrice`)  
3. Aggregate data by `CustomerID`  
4. Calculate R, F, and M values  
5. Assign RFM scores (1–5 scale)  
6. Segment customers into categories  
7. Visualize results using heatmaps and bar charts  

---

## 📈 Example Output

### 🔹 RFM Feature Correlation
![RFM Correlation Heatmap](images/rfm_heatmap.png)

### 🔹 Customer Segments
| Segment           | Count |
|-------------------|-------|
| Lost Customers    | 4338  |
| Loyal Customers   | 820   |
| Potential Loyal   | 480   |
| New Customers     | 200   |

---

## 🧰 Technologies Used
- **Python 3.10+**
- **Pandas**
- **Matplotlib / Seaborn**
- **Jupyter Notebook/ Spyder(Python 3.10+)**

---

## 🚀 How to Run
```bash
pip install pandas matplotlib seaborn openpyxl
jupyter notebook RFM_Analysis.ipynb

## 💡 Insights

Frequency and Monetary values show a strong positive correlation (0.55).

Recent buyers are more likely to have higher purchase frequency.

Useful for customer retention and targeted marketing strategies.



##  👩‍💻 Author

Mahjoobe Nazari
MSc in Computer Engineering | Aspiring Data Scientist
📬 LinkedIn
 | GitHub
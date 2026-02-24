import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random

# 1. Data Loading
df = pd.read_csv(r'C:\Users\AI_System-2\Documents\Data\OnlineRetail.csv', encoding='ISO-8859-1')

# 2. Data Cleaning
df = df.dropna(subset=['CustomerID'])
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

# 3. Competitor Price Simulation
def simulate_competitor(price):
    return round(price * random.uniform(0.90, 1.10), 2)

df['Competitor_Price'] = df['UnitPrice'].apply(simulate_competitor)

# 4. Dynamic Pricing Engine (Optimized Logic)
def suggest_price(row):
    our_price = row['UnitPrice']
    comp_price = row['Competitor_Price']
    
    # Loss-ah thavirkka 2% mattum koraikirom
    if comp_price < our_price:
        return round(our_price * 0.98, 2) 
    
    # Profit-ah yethura 7% strategy
    elif comp_price > our_price:
        return round(our_price * 1.07, 2)
        
    return our_price

# Applying the correct function name 'suggest_price'
df['Suggested_Price'] = df.apply(suggest_price, axis=1)

# 5. Result Preview
print("\n--- Pricing Engine Output ---")
print(df[['Description', 'UnitPrice', 'Competitor_Price', 'Suggested_Price']].head(10))

# 6. Revenue Calculations
df['Old_Revenue'] = df['Quantity'] * df['UnitPrice']
df['New_Revenue'] = df['Quantity'] * df['Suggested_Price']

total_old = df['Old_Revenue'].sum()
total_new = df['New_Revenue'].sum()
difference = total_new - total_old

print("\n--- Revenue Impact Analysis ---")
print(f"Total Revenue (Old Price): ${total_old:,.2f}")
print(f"Total Revenue (Suggested Price): ${total_new:,.2f}")
print(f"Potential Revenue Increase: ${difference:,.2f}")

# 7. Visualization
plt.figure(figsize=(8, 5))
revenue_data = [total_old, total_new]
labels = ['Old Revenue', 'New Revenue']

plt.bar(labels, revenue_data, color=['gray', 'green'])
plt.title('Potential Revenue Growth with Dynamic Pricing')
plt.ylabel('Revenue in Dollars')

for i, v in enumerate(revenue_data):
    plt.text(i, v, f"${v:,.0f}", ha='center', va='bottom', fontweight='bold')

plt.show()

from sklearn.linear_model import LinearRegression
import numpy as np

# 1. Feature selection (X and y)
X = df[['UnitPrice']] 
y = df['Quantity']

# 2. AI Model Training
model = LinearRegression()
model.fit(X, y)

# 3. Predict & Test
test_price = 5.0
predicted_sales = model.predict([[test_price]])

# Results
print("\n" + "="*40)
print("       🚀 AI SALES PREDICTION 🚀")
print("="*40)
print(f"Tested Price     : ${test_price}")
print(f"Predicted Sales  : {int(predicted_sales[0])} units")
print("="*40)

# Price range prediction (Mass touch)
prices_to_test = np.array([[1], [2], [5], [10]])
future_sales = model.predict(prices_to_test)

print("\n📈 AI Price-Demand Forecast:")
for p, s in zip(prices_to_test, future_sales):
    print(f"Price: ${p[0]}  -->  Expected Sales: {int(s)} units")
print("="*40)

import streamlit as st

# --- STREAMLIT DASHBOARD UI ---
st.title("🚀 AI Dynamic Pricing Dashboard")
st.write("Real-time Revenue Optimization & Sales Prediction")

# 1. Metric Display
col1, col2 = st.columns(2)
col1.metric("Old Revenue", f"${total_old:,.2f}")
col2.metric("New Revenue", f"${total_new:,.2f}", f"+${difference:,.2f}")

# 2. Interactive Prediction Slider
st.subheader("🤖 AI Sales Predictor")
user_price = st.slider("Select Price ($)", 0.0, 50.0, 5.0)
pred = model.predict(pd.DataFrame([[user_price]], columns=['UnitPrice']))[0]
st.success(f"Expected Sales Volume: {int(pred)} units")

# 3. Revenue Graph
st.subheader("📊 Revenue Growth Comparison")
fig, ax = plt.subplots()
ax.bar(['Old', 'New'], [total_old, total_new], color=['gray', 'green'])
st.pyplot(fig)
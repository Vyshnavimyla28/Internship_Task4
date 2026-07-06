#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import os


# In[4]:


try:
    file_path = r"C:\Users\siris\Downloads\Internship\Internship_Task4\sales_data.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError("Dataset not found.")

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("Dataset is empty.")

    print("Dataset loaded successfully!")
    df.head()

except Exception as e:
    print("Error:", e)


# In[5]:


print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()


# In[6]:


print("Missing Values:\n")
print(df.isnull().sum())


# In[7]:


df = df.drop_duplicates()
df = df.dropna()

print("Dataset cleaned successfully!")
print("New Shape:", df.shape)


# In[8]:


df.describe()


# In[9]:


total_sales = df["Total_Sales"].sum()

print("Total Sales: ₹{:,.2f}".format(total_sales))


# In[10]:


average_sales = df["Total_Sales"].mean()

print("Average Sales: ₹{:,.2f}".format(average_sales))


# In[11]:


total_quantity = df["Quantity"].sum()

print("Total Quantity Sold:", total_quantity)


# In[12]:


sales_by_product = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)

sales_by_product


# In[13]:


sales_by_region = df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)

sales_by_region


# In[14]:


best_product = sales_by_product.idxmax()

print("Best Selling Product:", best_product)


# In[15]:


best_region = sales_by_region.idxmax()

print("Highest Sales Region:", best_region)


# In[16]:


os.makedirs("visualizations", exist_ok=True)


# In[17]:


plt.figure(figsize=(8,5))

sales_by_product.plot(kind='bar')

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/sales_by_product.png")

plt.show()


# In[18]:


plt.figure(figsize=(7,7))

sales_by_region.plot(
    kind='pie',
    autopct='%1.1f%%',
    startangle=90
)

plt.ylabel("")
plt.title("Regional Sales Distribution")

plt.tight_layout()

plt.savefig("visualizations/regional_sales_distribution.png")

plt.show()


# In[19]:


print("PROJECT INSIGHTS")
print("-" * 50)

print(f"• Total Revenue Generated : ₹{total_sales:,.2f}")

print(f"• Average Sale Value : ₹{average_sales:,.2f}")

print(f"• Total Quantity Sold : {total_quantity}")

print(f"• Best Selling Product : {best_product}")

print(f"• Highest Revenue Region : {best_region}")

print("\nBusiness Insights:")

print("1. The best-selling product contributes the highest revenue.")

print("2. Regional analysis helps identify high-performing markets.")

print("3. Sales distribution can be used to improve marketing strategies.")

print("4. Product-wise analysis assists in inventory planning.")

print("5. Data visualization makes business trends easier to understand.")


# In[ ]:





import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("expenses.csv")

category_sum = df.groupby("category")["amount"].sum()

print("\nSpending by Category:")
print(category_sum)

# Bar Chart
plt.figure() 
category_sum.plot(kind="bar")
plt.title("Spending by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()

# Pie Chart
plt.figure()
category_sum.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense Distribution")
plt.ylabel("")
plt.show()
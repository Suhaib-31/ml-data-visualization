import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales_data.csv")

print(df)

# =========================
# Line Chart
# =========================

plt.figure(figsize=(8,5))

plt.plot(
    df["Month"],
    df["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("line_chart.png")

plt.show()

# =========================
# Bar Chart
# =========================

plt.figure(figsize=(8,5))

plt.bar(
    df["Month"],
    df["Sales"]
)

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("bar_chart.png")

plt.show()

# =========================
# Pie Chart
# =========================

plt.figure(figsize=(6,6))

plt.pie(
    df["Sales"],
    labels=df["Month"],
    autopct="%1.1f%%"
)

plt.title("Sales Distribution")

plt.savefig("pie_chart.png")

plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("books_dataset.csv")
df["Price"] = df["Price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

# Set style
sns.set_theme(style="whitegrid")

# ---- CHART 1: Rating Count (Pie Chart) ----
plt.figure(figsize=(8,8))
rating_counts = df["Rating"].value_counts().sort_index()
labels = ["1 Star","2 Stars","3 Stars","4 Stars","5 Stars"]
colors = ["#ff6b6b","#ffa94d","#ffd43b","#69db7c","#4dabf7"]
plt.pie(rating_counts, labels=labels, colors=colors,
        autopct="%1.1f%%", startangle=140)
plt.title("Books Distribution by Rating", fontsize=16, fontweight="bold")
plt.savefig("chart1_pie_rating.png", bbox_inches="tight")
plt.show()
print("Chart 1 saved!")

# ---- CHART 2: Top 10 Most Expensive Books ----
plt.figure(figsize=(12,6))
top10 = df.nlargest(10, "Price")
sns.barplot(x="Price", y="Title", data=top10, palette="Reds_r")
plt.title("Top 10 Most Expensive Books", fontsize=16, fontweight="bold")
plt.xlabel("Price (£)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart2_top10_expensive.png", bbox_inches="tight")
plt.show()
print("Chart 2 saved!")

# ---- CHART 3: Top 10 Cheapest Books ----
plt.figure(figsize=(12,6))
bottom10 = df.nsmallest(10, "Price")
sns.barplot(x="Price", y="Title", data=bottom10, palette="Greens_r")
plt.title("Top 10 Cheapest Books", fontsize=16, fontweight="bold")
plt.xlabel("Price (£)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart3_top10_cheapest.png", bbox_inches="tight")
plt.show()
print("Chart 3 saved!")

# ---- CHART 4: Price Boxplot by Rating ----
plt.figure(figsize=(10,6))
sns.boxplot(x="Rating", y="Price", data=df, palette="Set2")
plt.title("Price Range by Rating", fontsize=16, fontweight="bold")
plt.xlabel("Rating (1-5)")
plt.ylabel("Price (£)")
plt.savefig("chart4_boxplot.png", bbox_inches="tight")
plt.show()
print("Chart 4 saved!")

# ---- CHART 5: Heatmap ----
plt.figure(figsize=(8,5))
corr = df[["Price","Rating"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap", fontsize=16, fontweight="bold")
plt.savefig("chart5_heatmap.png", bbox_inches="tight")
plt.show()
print("Chart 5 saved!")

print("\nAll 5 charts saved successfully!")
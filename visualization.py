import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("books_data.csv")

# Clean Price column
df['Price'] = df['Price'].str.replace('Â£', '', regex=False)
df['Price'] = df['Price'].astype(float)

# --------------------------------------------------
# Data Story / Statistical Insight
# --------------------------------------------------
average_price = df["Price"].mean()

print("Average Price:", average_price)

# --------------------------------------------------
# Visualization 1
# Distribution of Book Prices
# --------------------------------------------------
plt.figure(figsize=(8,5))
sns.histplot(df['Price'], bins=10)

plt.title("Distribution of Book Prices")
plt.xlabel("Price")
plt.ylabel("Number of Books")

plt.savefig("output_screenshots/price_distribution.png")
plt.show()

# --------------------------------------------------
# Visualization 2
# Top 10 Most Expensive Books
# --------------------------------------------------
top_books = df.sort_values("Price", ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x="Price", y="Title", data=top_books)

plt.title("Top 10 Most Expensive Books")

plt.savefig("output_screenshots/top_expensive_books.png")
plt.show()
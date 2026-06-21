
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("quotes.csv")

# Top Authors Bar Chart
top_authors = df["Author"].value_counts().head(10)

plt.figure(figsize=(8,5))
top_authors.plot(kind="bar")

plt.title("Top Authors")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")

plt.tight_layout()
plt.savefig("top_authors.png")

plt.show()
import pandas as pd
import numpy
import matplotlib.pyplot as plt

df = pd.read_csv("AmesHousing.csv")

# Histogram 
# plt.hist(df["Lot Area"], bins=1000)
# plt.title("Lot Area")
# plt.show()

# Box-Plot
# plt.boxplot(df["Lot Area"].dropna())
# plt.title("Lot Area")
# plt.show()

# Scatter-Plot
# plt.scatter(df["Gr Liv Area"].dropna(), df["SalePrice"].dropna())
# plt.title("Gr Liv Area vs Sales Price")
# plt.xlabel("Above Ground Living Area ft^2")
# plt.ylabel("Sale Price")
# plt.show()

# Bar Graph group into neighborhoods and find means.
averages = df.groupby("Neighborhood")["SalePrice"].mean()
plt.bar(averages.index, averages.to_numpy(dtype=float))
plt.xlabel("Neighborhood")
plt.ylabel("Average sale price")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

counts = df["Neighborhood"].value_counts()
plt.bar(counts.index.to_numpy(), counts.to_numpy())
plt.title("House Style Popularity")
plt.xlabel("House Style")
plt.xticks(rotation=90)
plt.show()

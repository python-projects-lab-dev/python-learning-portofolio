import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("03-ΘΕ-02-ΥΕ-03-dataset.csv")
plt.plot(df["Year"],df["Age"])
plt.title("Oscar Awards")
plt.xlabel("Year")
plt.ylabel("Winner Age")
plt.show()

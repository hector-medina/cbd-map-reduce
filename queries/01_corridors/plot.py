import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("output_corridors.txt", sep="\t", header=None, names=["corridor", "participants"])

top = df.sort_values("participants", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top["corridor"], top["participants"])
plt.xlabel("Participants")
plt.ylabel("Corridor")
plt.title("Top 10 Erasmus mobility corridors")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
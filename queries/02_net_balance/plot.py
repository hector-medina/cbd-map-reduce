import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "output_net_balance.txt",
    sep="\t",
    header=None,
    names=["country", "received", "sent", "balance"]
)

top = df.sort_values("balance", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top["country"], top["balance"])
plt.xlabel("Net mobility balance")
plt.ylabel("Country")
plt.title("Top Erasmus receiving countries by net balance")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
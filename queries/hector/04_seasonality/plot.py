import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "output_seasonality.txt",
    sep="\t",
    header=None,
    names=[
        "country",
        "total_participants",
        "peak_month",
        "peak_month_participants",
        "monthly_average",
        "seasonality_index"
    ]
)

# Nos quedamos con los 10 países con mayor estacionalidad
top = df.sort_values("seasonality_index", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top["country"], top["seasonality_index"])

plt.xlabel("Seasonality index")
plt.ylabel("Country")
plt.title("Top countries by Erasmus mobility seasonality")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
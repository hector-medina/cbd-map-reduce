import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "output_inclusion.txt",
    sep="\t",
    header=None,
    names=["field", "total_participants", "fewer_opportunities", "inclusion_percentage"]
)

# Quitamos el símbolo % y convertimos a número
df["inclusion_percentage"] = (
    df["inclusion_percentage"]
    .str.replace("%", "", regex=False)
    .astype(float)
)

# Ordenamos de mayor a menor porcentaje de inclusión
df = df.sort_values("inclusion_percentage", ascending=False)

plt.figure(figsize=(10, 6))
plt.barh(df["field"], df["inclusion_percentage"])
plt.xlabel("Inclusion percentage (%)")
plt.ylabel("Educational sector")
plt.title("Erasmus inclusion index by educational sector")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
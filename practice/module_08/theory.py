from pathlib import Path

import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent

districts = ["Angered", "Majorna", "Centrum"]
median_price = [1.6, 3.4, 4.2]

fig, ax = plt.subplots()
ax.bar(districts, median_price)
ax.set_title("Centrum costs more than twice as much as Angered")
ax.set_xlabel("District")
ax.set_ylabel("Median price (million SEK)")
fig.savefig(PRACTICE / "figures" / "first_figure.png", bbox_inches="tight")
print("Saved practice/figures/first_figure.png")
import matplotlib.pyplot as plt
import numpy as np


controls = ["Bias", "Fuzz", "Clean"]
settings = [("Low", 0, "black"), ("Mid", 3, "mediumblue"), ("High", 6, "darkred")]

fig, axes = plt.subplots(1, 3, figsize=(10, 4))

for ax, control in zip(axes, controls):
    data = np.genfromtxt(f"{control.upper()}.csv", delimiter=",", skip_header=3)

    for setting, col, color in settings:
        samples = data[:, col:col + 3]
        _, ch1, ch2 = samples[np.isfinite(samples).all(axis=1)].T
        ax.scatter(ch1, ch2, label=setting, color=color, s=5, linewidths=0, alpha=0.5)

    ax.set_title(control, fontsize=12, fontweight="bold")
    ax.set_xlabel("CH1 voltage (V)")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)

axes[0].set_ylabel("CH2 voltage (V)")

handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=3)

fig.tight_layout(rect=(0, 0.1, 1, 1))
fig.savefig("transfer_curves.png", dpi=300, bbox_inches="tight")
plt.show()

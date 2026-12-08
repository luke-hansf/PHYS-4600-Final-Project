import matplotlib.pyplot as plt
import numpy as np

data = np.genfromtxt("FINAL.csv", delimiter=",", skip_header=3)

fig, axes = plt.subplots(3, 1, figsize=(7, 8), sharex=True, sharey=True, constrained_layout=True)

settings = [("Low", 0), ("Medium", 3), ("High", 6)]
for ax, (setting, col) in zip(axes, settings):
    
    time, ch1, ch2 = data[:, col:col + 3].T
    time_ms = time * 1000

    ax.plot(time_ms, ch1, color="black", label="C4 (CH1)")
    ax.plot(time_ms, ch2, color="mediumblue", label="Final output (CH2)")
    
    ax.set_title(f"{setting} FUZZ", loc="left")
    ax.set_ylabel("Voltage (V)")

axes[0].set_xlim(-6.5, 6.5)
axes[0].set_ylim(-1,1)
axes[0].legend(ncol=2, loc="lower right", bbox_to_anchor=(1, 1))
axes[-1].set_xlabel("Time from trigger (ms)")

fig.savefig("FINAL_Fuzz.png", dpi=300, bbox_inches="tight")
plt.show()

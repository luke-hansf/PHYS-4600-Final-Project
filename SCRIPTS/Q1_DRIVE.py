import matplotlib.pyplot as plt
import numpy as np


data = np.genfromtxt("Q1DRIVE.csv", delimiter=",", skip_header=3)
settings = ["Low", "Mid", "High"]
swings = []

fig, axes = plt.subplots(3, 1, figsize=(7, 6), sharex=True, sharey=True,
                         layout="constrained")

for ax, setting, col in zip(axes, settings, [0, 3, 6]):
    samples = data[:, col:col + 3]
    samples = samples[np.isfinite(samples).all(axis=1)]
    samples[:, 2] /= 10
    time, ch1, ch2 = samples.T
    lower, upper = np.percentile(samples[:, 1:], [1, 99], axis=0)
    swings.append(upper - lower)

    time_ms = time * 1000
    view = np.abs(time_ms) <= 6.5

    ax.plot(time_ms[view], ch1[view], color="black", label="Pin 14")
    ax.plot(time_ms[view], ch2[view], color="mediumblue", label="Q1 collector")

    ax.set_title(f"{setting} drive", loc="left")

axes[0].set_xlim(-6.5, 6.5)
axes[0].legend(ncol=2)
fig.supxlabel("Time from trigger (ms)")
fig.supylabel("Voltage (V)")
fig.savefig("q1_drive.png", dpi=300, bbox_inches="tight")

swing_in, swing_out = np.array(swings).T

fig, ax = plt.subplots(figsize=(6, 5))

ax.scatter(swing_in, swing_out, color=["black", "darkorange", "mediumblue"])
for setting, x, y in zip(settings, swing_in, swing_out):
    ax.annotate(setting, (x, y), xytext=(0, 7), textcoords="offset points", ha="center")

low_gain = swing_out[0] / swing_in[0]
x = np.array([0, swing_in.max()])

ax.plot(x, low_gain * x, "--", color="gray", label="Low-drive gain")

ax.set(title="Gain compression", xlabel="Pin 14 swing (V)", ylabel="Collector swing (V)")
ax.legend()

fig.savefig("q1_gain_compression.png", dpi=300, bbox_inches="tight")
plt.show()

import matplotlib.pyplot as plt
import numpy as np


frequencies = [82, 110, 147, 196, 247, 330, 392]
amplitudes = []

measurements = np.genfromtxt("IC1.csv", delimiter=",", skip_header=3)
for index, hz in enumerate(frequencies):
    data = measurements[:, 3 * index:3 * index + 3]
    time, ch1, ch2 = data[np.isfinite(data).all(axis=1)].T
    amplitudes.append((np.ptp(ch1) / 2, np.ptp(ch2) / 2))

    time_ms = time * 1000
    view = np.abs(time_ms) <= 6.5

    fig, ax = plt.subplots(figsize=(6, 3.5))

    ax.plot(time_ms[view], ch1[view], color="black", label="C4 (CH1)")
    ax.plot(time_ms[view], ch2[view], color="mediumblue", label="IC1 pin 14 (CH2)")

    ax.set(xlim=(-6.5, 6.5), xlabel="Time from trigger (ms)", ylabel="Voltage (V)")
    ax.legend(ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1))

    fig.savefig(f"C4_p14_{hz}HZ.png", dpi=300, bbox_inches="tight")

amp_in, amp_out = np.array(amplitudes).T

# Input and output amplitudes
fig, ax = plt.subplots(figsize=(6, 5))

ax.plot(frequencies, amp_in, "ko-", label="C4 (CH1)")
ax.plot(frequencies, amp_out, "bs--", label="IC1 pin 14 (CH2)")

ax.set(xlabel="Frequency (Hz)", ylabel="Peak amplitude (V)", xticks=frequencies)
ax.legend()

fig.savefig("C4_p14_amplitudes.png", dpi=300, bbox_inches="tight")
plt.show()

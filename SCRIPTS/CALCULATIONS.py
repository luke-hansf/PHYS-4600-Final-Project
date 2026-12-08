import numpy as np


def traces(filename):
    
    data = np.loadtxt(filename, delimiter=",", skiprows=3)
    for col in range(0, data.shape[1], 3):
        yield data[:, col + 1], data[:, col + 2]


frequencies = [82, 110, 147, 196, 247, 330, 392]
settings = ["Low", "Medium", "High"]
predicted = 1 + 330 / 100 
gains = []

print("IC1 gain from C4 to pin 14")
print("Vpp = maximum - minimum; gain = output Vpp / input Vpp")
for hz, (ch1, ch2) in zip(frequencies, traces("IC1.csv")):
    vin, vout = np.ptp(ch1), np.ptp(ch2)
    gain = vout / vin
    gains.append(gain)
    print(f"{hz:3} Hz: {vout:.2f} V / {vin:.2f} V = {gain:.2f} ({20 * np.log10(gain):.2f} dB)")

average = np.mean(gains)
print(f"Range: {min(gains):.2f} to {max(gains):.2f}")
print(f"Mean: {average:.2f}; predicted: {predicted:.2f}; difference: {(average / predicted - 1) * 100:+.1f}%")

print("\nQ1 drive (collector CH2 divided by 10 as in Q1_DRIVE.py)")
for setting, (ch1, ch2) in zip(settings, traces("Q1DRIVE.csv")):
    collector = ch2 / 10
    vin, vout = np.ptp(ch1), np.ptp(collector)
    lower, upper = np.percentile([ch1, collector], [1, 99], axis=1)
    swing_in, swing_out = upper - lower
    print(f"{setting:6}: pin 14 {vin:.2f} Vpp, collector {vout:.2f} Vpp, gain magnitude {vout / vin:.2f}")
    print(f"        Compression plot swings: input {swing_in:.2f} V, output {swing_out:.2f} V")

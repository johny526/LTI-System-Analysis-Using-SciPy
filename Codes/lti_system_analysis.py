import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import fftconvolve
from scipy.fft import fft, fftshift

# -------------------------------------------------
# Time axis
# -------------------------------------------------
t = np.linspace(0, 2, 5000)
dt = t[1] - t[0]

# -------------------------------------------------
# Impulse response h(t) = e^{-a t}u(t)
# -------------------------------------------------
a = 5
h = np.exp(-a * t)

# -------------------------------------------------
# Input signals
# -------------------------------------------------
x_step = np.ones_like(t)
x_sine = np.sin(2 * np.pi * 2 * t)
x_pulse = np.where((t >= 0.4) & (t <= 0.6), 1, 0)

# -------------------------------------------------
# Convolution (time-domain)
# -------------------------------------------------
def convolve(x, h):
    y = fftconvolve(x, h) * dt
    return y[:len(t)]

y_step = convolve(x_step, h)
y_sine = convolve(x_sine, h)
y_pulse = convolve(x_pulse, h)

# -------------------------------------------------
# Frequency response
# -------------------------------------------------
def freq_response(signal):
    S = fftshift(fft(signal)) * dt
    f = fftshift(np.fft.fftfreq(len(signal), d=dt))
    return f, np.abs(S), np.angle(S)

f_h, H_mag, H_phase = freq_response(h)

# -------------------------------------------------
# Plot impulse response
# -------------------------------------------------
plt.figure(figsize=(8,3))
plt.plot(t, h)
plt.title("Impulse Response h(t)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.tight_layout()
plt.show()

# -------------------------------------------------
# Time-domain input/output plots
# -------------------------------------------------
signals = [
    ("Step Input", x_step, y_step),
    ("Sinusoidal Input", x_sine, y_sine),
    ("Pulse Input", x_pulse, y_pulse)
]

for title, x, y in signals:
    plt.figure(figsize=(10, 3))
    plt.plot(t, x, label="Input")
    plt.plot(t, y, label="Output")
    plt.title(f"{title}: Input vs Output")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()

# -------------------------------------------------
# Frequency response plots
# -------------------------------------------------
# -------------------------------------------------
# Theoretical frequency response
# -------------------------------------------------
f = np.linspace(-10, 10, 2000)

H = 1 / (a + 1j * 2 * np.pi * f)

H_mag = np.abs(H)
H_phase = np.angle(H)

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(f, H_mag)
plt.title("Magnitude Response |H(f)|")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.grid()

plt.subplot(1, 2, 2)
plt.plot(f, H_phase)
plt.title("Phase Response ∠H(f)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Phase (rad)")
plt.grid()

plt.tight_layout()
plt.show()

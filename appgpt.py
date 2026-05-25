import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz

# -------------------------
# Given parameters
# -------------------------
fs = 480
f0 = 60
N = 3

w0 = 2 * np.pi * f0 / fs

# -------------------------
# FIR filters (Rockefeller-Udren style projection)
# -------------------------
n = np.arange(N)

h_real = np.cos(n * w0)
h_imag = -np.sin(n * w0)

print("Real filter:", h_real)
print("Imag filter:", h_imag)

# -------------------------
# Frequency response
# -------------------------
w, H_r = freqz(h_real, worN=1024)
_, H_i = freqz(h_imag, worN=1024)

freq = w * fs / (2 * np.pi)

plt.figure()
plt.plot(freq, np.abs(H_r), label="Real filter")
plt.plot(freq, np.abs(H_i), label="Imag filter")
plt.title("Magnitude Response of Phasor Filters")
plt.xlabel("Frequency (Hz)")
plt.ylabel("|H(f)|")
plt.legend()
plt.grid()
#plt.show()

# Phase Response
plt.figure()
plt.plot(freq, np.angle(H_r), label="Real Filter")
plt.plot(freq, np.angle(H_i), label="Imag Filter")
plt.title("Phase Response of Filters")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Phase (rad)")
plt.grid()
plt.legend()

samples = np.array([
    714,
    2218,
    2314,
    1233,
    -99,
    -1195,
    -1699,
    -1029,
    714,
    2219,
    2314,
    1233,
    -99,
    -1195,
    -1699
])

# Sample indices
n = np.arange(1, len(samples) + 1)

# ---------------------------------------------------------
# System Parameters
# ---------------------------------------------------------

f = 60                  # Fundamental frequency (Hz)
fs = 480                # Sampling frequency (Hz)

omega = 2 * np.pi * f
delta_T = 1 / fs

# ---------------------------------------------------------
# Rockefeller & Udren Real and Imaginary Coefficients
# ---------------------------------------------------------

real_coeff = []
imag_coeff = []

# Using:
# Real  = (V[n+1] - V[n-1]) / (2*w*delta_T)
# Imag  = (V[n+1] - 2V[n] + V[n-1]) / (w*delta_T)^2

for k in range(1, len(samples)-1):

    real = (samples[k+1] - samples[k-1]) / (2 * omega * delta_T)

    imag = (samples[k+1]
            - 2*samples[k]
            + samples[k-1]) / ((omega * delta_T) ** 2)

    real_coeff.append(real)
    imag_coeff.append(imag)

# X-axis for calculated points
k_axis = np.arange(2, len(samples))

# ---------------------------------------------------------
# Plot Graphs
# ---------------------------------------------------------

plt.figure(figsize=(12,8))

# Original Signal
plt.subplot(3,1,1)
plt.plot(n, samples, marker='o')
plt.title('Digitized Voltage Samples')
plt.xlabel('Sample Number')
plt.ylabel('Voltage')
plt.grid(True)

# Real Coefficient
plt.subplot(3,1,2)
plt.plot(k_axis, real_coeff, marker='o')
plt.title('Real Coefficient Response')
plt.xlabel('Sample Number')
plt.ylabel('Real Coefficient')
plt.grid(True)

# Imaginary Coefficient
plt.subplot(3,1,3)
plt.plot(k_axis, imag_coeff, marker='o')
plt.title('Imaginary Coefficient Response')
plt.xlabel('Sample Number')
plt.ylabel('Imaginary Coefficient')
plt.grid(True)

plt.tight_layout()
plt.show()
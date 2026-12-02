# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 19:32:47 2026

@author: emmba
"""

import numpy as np
from matplotlib import pyplot as plt

# Given values
m = 2
k = 3
y0 = 2
v0 = 0
dt = 0.01
t_end = 20

# Change C2 for each run
C2 = 7

# Time values
t = np.arange(0, t_end + dt, dt)

# Create position and velocity arrays
y = np.zeros(len(t))
v = np.zeros(len(t))

# Initial conditions
y[0] = y0
v[0] = v0

# Euler method
for i in range(len(t) - 1):
    y[i+1] = y[i] + v[i] * dt
    v[i+1] = v[i] + (-(k/m)*y[i] - (C2/m)*v[i]) * dt

# Plot position versus time
plt.plot(t, y)
plt.xlabel("Time (seconds)")
plt.ylabel("Position")
plt.title("Harmonic Oscillator, C2 = " + str(C2))
plt.grid()
plt.savefig("harmonic.png")
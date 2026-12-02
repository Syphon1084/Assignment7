# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 19:51:28 2026

@author: emmba
"""

import numpy as np
from matplotlib import pyplot as plt

# Given values
v0 = 4
m = 70
P = 400
dt = 0.1

# Time values
t = np.arange(0, 200 + dt, dt)

# Velocity array
v = np.zeros(len(t))
v[0] = v0

# Euler method
for i in range(len(t) - 1):

    dv = P / (m * v[i])

    v[i+1] = v[i] + dv * dt

# Plot velocity versus time
plt.plot(t, v)
plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")
plt.title("Cycling Without Drag")
plt.grid()
plt.savefig("bicycle.png")

# Display results
print("Initial velocity:", v[0], "m/s")
print("Final velocity:", v[-1], "m/s")

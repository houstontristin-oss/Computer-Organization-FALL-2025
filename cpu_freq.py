"""
Get CPU frequency information using psutil.

CS / CMPE 2210
Computer Organization
Clayton Cafiero <cbcafier@uvm.edu>
2025-09-07
"""

import psutil

freq = psutil.cpu_freq()
print(f"CPU frequency:")
print(f"\tCurrent: {freq.current / 1000:.2f} GHz")
print(f"\tMinimum: {freq.min / 1000:.2f} GHz")
print(f"\tMaximum: {freq.max / 1000:.2f} GHz")

# For CPI/MIPS calculations, use maximum
clock_rate_hz = freq.max * 1e6
print(f"Nominal clock rate for calculations: {clock_rate_hz:.0f} Hz")

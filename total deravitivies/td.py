
import numpy as np
import matplotlib.pyplot as plt

# Define the parameter t
t = np.linspace(0, 10, 100)

# Define x and y as functions of t
x = t
y = 2 * t

# Define the function z = x² + y²
z = x**2 + y**2

# Calculate total derivative
dz_dt = 10 * t

# Display the results
print("   t       x       y       z       dz/dt")
for i in range(0, 100, 10):
    print(f"{t[i]:.2f}   {x[i]:.2f}   {y[i]:.2f}   {z[i]:.2f}   {dz_dt[i]:.2f}")

# Plot the function and its total derivative
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.plot(t, z, label="z = x² + y²")
plt.xlabel("t")
plt.ylabel("z")
plt.title("Function z")
plt.grid()
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(t, dz_dt, color="red", label="dz/dt = 10t")
plt.xlabel("t")
plt.ylabel("Total Derivative")
plt.title("Total Derivative")
plt.grid()
plt.legend()

plt.tight_layout()
plt.show()

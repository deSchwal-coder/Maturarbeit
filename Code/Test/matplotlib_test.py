import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

fig = plt.figure(figsize=(8, 5))
ax = fig.add_subplot(projection="3d")

x = np.arange(-5, 5, 0.1)
y = np.arange(-5, 5, 0.1)

print(x.sum(axis=0))

X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y)

ax.plot_surface(X, Y, Z, cmap="plasma")
ax.view_init(51, 15)

ax.set_xlabel("x-Achse")
ax.set_ylabel("y-Achse")
ax.set_zlabel("z-Achse")

ax.set_xlim([min(x), max(x)])
ax.set_ylim([min(y), max(y)])
ax.set_zlim([0, 1.2])

ax.set_title("3D")
ax.grid(True, alpha=0.5)

plt.show()

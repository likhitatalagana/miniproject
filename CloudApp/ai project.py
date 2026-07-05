import cv2
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Load the X-ray image
img = cv2.imread('TB_CXR.jpg', 0)  # Grayscale
img = cv2.resize(img, (256, 256))

# Threshold to isolate bright TB area (simulate enhancement)
_, mask = cv2.threshold(img, 160, 255, cv2.THRESH_BINARY)

# Create circular revolve effect
angles = np.linspace(0, 2*np.pi, 100)
z_vals = np.linspace(0, 1, img.shape[0])

X, Z = np.meshgrid(np.cos(angles), z_vals)
Y, _ = np.meshgrid(np.sin(angles), z_vals)

# Map pixel brightness to radius (simulate 3D "depth" illusion)
radii = mask / 255.0 * 0.5  # Normalize and scale

# Extrude TB area into 3D
X = X * radii
Y = Y * radii

# Plot it
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, facecolors=plt.cm.inferno(radii), rstride=1, cstride=1, linewidth=0, antialiased=False)

ax.set_title('Pseudo-3D Revolve of TB-Affected Lung Area')
ax.set_axis_off()
plt.show()

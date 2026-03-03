import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# =========================
# READ EXISTING TRACK FILE
# =========================
print("📖 Reading Track.txt...")

points = []
with open("Track2.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line:  # Skip empty lines
            coords = line.split()
            if len(coords) >= 3:
                x, y, z = float(coords[0]), float(coords[1]), float(coords[2])
                points.append((x, y, z))

points = np.array(points)
print(f"✅ Loaded {len(points)} points from Track.txt")

# =========================
# DISPLAY TRACK STATISTICS
# =========================
print("\n📊 Track Statistics:")
print(f"   X range: [{points[:, 0].min():.2f}, {points[:, 0].max():.2f}]")
print(f"   Y range: [{points[:, 1].min():.2f}, {points[:, 1].max():.2f}]")
print(f"   Z range: [{points[:, 2].min():.2f}, {points[:, 2].max():.2f}]")

# =========================
# 2D MAP (TOP-DOWN VIEW)
# =========================
plt.figure(figsize=(10, 10))
plt.plot(points[:, 0], points[:, 2], color="blue", linewidth=2, marker='o', markersize=2)
plt.scatter(points[0, 0], points[0, 2], color="green", s=100, zorder=5, label="Start")
plt.scatter(points[-1, 0], points[-1, 2], color="red", s=100, zorder=5, label="End")
plt.title("Track Minimap (Top-Down View: X-Z Plane)", fontsize=14, fontweight='bold')
plt.xlabel("X Coordinate", fontsize=12)
plt.ylabel("Z Coordinate", fontsize=12)
plt.axis("equal")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("track_map_topdown.png", dpi=300, bbox_inches='tight')
print("🗺️  track_map_topdown.png saved")
plt.show()

# =========================
# 3D VISUALIZATION
# =========================
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection="3d")

# Plot track path
ax.plot(points[:, 0], points[:, 2], points[:, 1], color="blue", linewidth=2, label="Track Path")

# Mark start and end
ax.scatter(points[0, 0], points[0, 2], points[0, 1], color="green", s=150, label="Start", zorder=5)
ax.scatter(points[-1, 0], points[-1, 2], points[-1, 1], color="red", s=150, label="End", zorder=5)

ax.set_title("3D Track Visualization", fontsize=14, fontweight='bold')
ax.set_xlabel("X Coordinate", fontsize=11)
ax.set_ylabel("Z Coordinate", fontsize=11)
ax.set_zlabel("Y Coordinate (Height)", fontsize=11)
ax.legend()

# Set good viewing angle
ax.view_init(elev=25, azim=45)

plt.tight_layout()
plt.savefig("track_3d_view.png", dpi=300, bbox_inches='tight')
print("🏁 track_3d_view.png saved")
plt.show()

# =========================
# MULTIPLE 3D VIEWS
# =========================
fig = plt.figure(figsize=(16, 12))

views = [
    (30, 45, "Perspective View"),
    (90, 0, "Top View"),
    (0, 0, "Front View"),
    (0, 90, "Side View")
]

for idx, (elev, azim, title) in enumerate(views, 1):
    ax = fig.add_subplot(2, 2, idx, projection="3d")
    ax.plot(points[:, 0], points[:, 2], points[:, 1], color="blue", linewidth=2)
    ax.scatter(points[0, 0], points[0, 2], points[0, 1], color="green", s=100, zorder=5)
    ax.scatter(points[-1, 0], points[-1, 2], points[-1, 1], color="red", s=100, zorder=5)
    
    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.set_xlabel("X")
    ax.set_ylabel("Z")
    ax.set_zlabel("Y")
    ax.view_init(elev=elev, azim=azim)

plt.tight_layout()
plt.savefig("track_multiple_views.png", dpi=300, bbox_inches='tight')
print("👁️  track_multiple_views.png saved")
plt.show()

print("\n🎉 Visualization complete!")
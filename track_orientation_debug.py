import numpy as np
import math

# ============================
# LOAD TRACK POINTS
# ============================
track = np.loadtxt("track2.txt")

# Assuming columns: X Z Y or X Y Z
# Adjust if needed:
X = track[:, 0]
Z = track[:, 1]   # swap if necessary

# ============================
# Compute average forward vector
# ============================
directions = []

for i in range(len(track) - 1):
    p0 = np.array([X[i], Z[i]])
    p1 = np.array([X[i+1], Z[i+1]])
    d = p1 - p0
    if np.linalg.norm(d) > 0:
        directions.append(d / np.linalg.norm(d))

directions = np.array(directions)
avg_dir = directions.mean(axis=0)
avg_dir /= np.linalg.norm(avg_dir)

dx, dz = avg_dir

# ============================
# Compute yaw
# ============================
track_yaw = math.atan2(dx, dz)

print("\n=== TRACK GLOBAL DIRECTION ===")
print(f"Average direction: {avg_dir}")
print(f"Track yaw (rad): {track_yaw:.4f}")
print(f"Track yaw (deg): {math.degrees(track_yaw):.2f}")

# ============================
# Expected map forward
# ============================
# Mario Kart map visually faces -Z
map_forward_yaw = math.pi  # -Z

rotation_needed = map_forward_yaw - track_yaw

print("\n=== REQUIRED CORRECTION ===")
print(f"Rotation needed (rad): {rotation_needed:.4f}")
print(f"Rotation needed (deg): {math.degrees(rotation_needed):.2f}")

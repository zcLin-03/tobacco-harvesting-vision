"""Offline version of the ROS stem projection and direction calculation."""
from math import isfinite

FX = FY = 554.254691191187
CX, CY = 320.5, 240.5


def direction(offset_m):
    if abs(offset_m) < 0.01:
        return 0
    return 1 if offset_m > 0 else -1


def locate(detections, depth_mm, width=640, height=480):
    """Use (cx, cy, w, h, confidence) boxes and a registered depth lookup."""
    boxes = [box for box in detections if all(map(isfinite, box)) and box[4] > 0]
    if not boxes:
        return None
    u, v, _, _, confidence = max(boxes, key=lambda box: box[4])
    if not (0 <= u < width and 0 <= v < height):
        return None
    u, v = int(u), int(v)
    mm = depth_mm(u, v)
    if mm is None or not isfinite(mm) or mm <= 0:
        return None
    z = mm / 1000
    x, y = (u - CX) * z / FX, (v - CY) * z / FY
    return (x, y, z), (direction(x), direction(y))


if __name__ == "__main__":
    boxes = [(300, 180, 18, 90, .45), (360, 220, 14, 75, .90)]
    for distance in [500, 1000, 0]:
        print(f"Synthetic depth {distance} mm:", locate(boxes, lambda u, v: distance))


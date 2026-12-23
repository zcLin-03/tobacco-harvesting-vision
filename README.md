# Tobacco harvesting robot · RGB-D stem localization

**How can a robot turn a detection into an alignment signal?** My work on an agricultural robotics project focused on finding the stem, estimating its location in camera coordinates and indicating which way the image target was offset.

## From camera frames to alignment

```mermaid
flowchart LR
    A[RGB image] --> B[YOLO stem boxes]
    B --> C[Highest confidence center]
    C --> D[Camera coordinates]
    E[Registered depth] --> D
    D --> F[Two direction signs]
```

The ROS prototype uses Python for box selection and a C++ node for depth lookup and projection. Earlier tests produced competing detections and sometimes framed the whole plant. An additional collection of over 400 images supported retraining. Keeping one high-confidence box simplified the downstream interface, though confidence alone cannot guarantee the same stem is tracked across frames.

1. Select the highest-confidence stem box. Check the center pixel against the depth image bounds.
2. Read depth in millimetres and convert to metres. Skip invalid depth.
3. Project the pixel into the camera frame with `X = (u − cx) Z / fx` and `Y = (v − cy) Z / fy`.
4. Publish a sign per axis. Offsets strictly inside ±10 mm produce zero. Positive X points right and positive Y points down in the optical frame.

## Offline example

The [Python example](localize.py) reimplements the geometry and direction logic with the prototype's fixed intrinsics. Run `python localize.py` and `python -m unittest -v` with Python 3.9+.

| Synthetic input at pixel (360, 220) | Camera XYZ in mm | Direction |
|---|---|---|
| 500 mm depth | (35.63, −18.49, 500) | (+1, −1) |
| 1000 mm depth | (71.27, −36.99, 1000) | (+1, −1) |
| Zero depth | No point | No output |

These synthetic checks cover geometry, bounds and missing depth. A single center pixel can fall on the background. For deployment, I would compare a median inside the stem mask with the current point sample, check RGB and depth timestamps, and validate calibration against measured targets. The signs describe camera offsets only. They are not actuator commands or a complete harvesting controller.

[All engineering projects](https://github.com/2339608419/robotics-portfolio)


# roomform

> **💻 Repo** · 💻 open-source · **2026**

| | |
|---|---|
| **Venue** | Open-source (Apache-2.0) |
| **Authors / org** | J. Chiu, M. Zhou, P. Bourne |
| **Input** | Registered indoor point cloud (.ply, ARKit exports, RGB-D reconstructions) |
| **Output** | scene.json + scene.glb: walls, openings, classified oriented object boxes, per-object points |

## What it does
Open RoomPlan-style pipeline for any point cloud, with a debug viewer and a browser editor for moving objects. Backends include PTv3, SpatialLM and UniDet3D (some CC BY-NC).

## Why it matters for SceneWeaver
Very close to the SceneWeaver idea on the LiDAR side: point cloud to structured, editable scene JSON. Could be a ground-truth/baseline tool for CRADLE scans.

## Links
[💻 code](https://github.com/johnathanchiu/roomform)

---
<sub>Date note: v0.1.0, 119 commits when reviewed; creation date not verified</sub>

[← Back to timeline](../README.md)

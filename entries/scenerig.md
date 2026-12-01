# SceneRig

> **📄 Paper** · 🧪 preprint · **21/10/2026**

| | |
|---|---|
| **Venue** | arXiv 2026 |
| **Authors / org** | R. Luo, Y. Liu, D. Cao, M. Tancik, S. Buch, C. Stearns, W. Xian (Luma AI, Cornell) |
| **Input** | Single RGB image |
| **Output** | Editable simulation-ready scene exported as USD (meshes, textures, lights, cameras, collision geometry, physical properties) |

## What it does
Agentic system: reconstructs objects, supports and relations, builds a persistent Blender scene, then runs edit-and-validate loops in a physics simulator. Reported vs VIGA: instance segmentation ARI 0.878 vs 0.283, placement error 2.4 cm vs 4.9 cm, stability pass rate 100% vs 10%. Reported vs SimFoundry: real-sim policy agreement 69% vs 54%, trajectory replay success 80% vs 36%.

## Why it matters for SceneWeaver
Currently the closest published system to SceneWeaver, including USD export with collision geometry. Robotics tests use calibrated RGB-D inputs, tabletop workspaces and an armless head-camera image.

## Links
[📄 paper](https://arxiv.org/abs/2610.28585) · [🌐 site](https://red-fairy.github.io/SceneRig/) · [💻 code](https://github.com/Red-Fairy/SceneRig)

---
<sub>Date note: arXiv lists 21/10/2026 as the v1 submission date. An earlier note had 20/10/2026; re-check the arXiv listing if the exact day matters.</sub>

[← Back to timeline](../README.md)

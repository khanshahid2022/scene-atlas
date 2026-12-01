<div align="center">

<img src="assets/banner.svg" alt="Scene Atlas" width="100%"/>

**A living, chronological map of tools and research that turn images, scans and prompts into editable 3D scenes for robot simulation.**

![entries](https://img.shields.io/badge/entries-35-0b7285?style=flat-square)
![papers](https://img.shields.io/badge/papers-24-1c7ed6?style=flat-square)
![with code](https://img.shields.io/badge/with%20code-10-2b8a3e?style=flat-square)
![focus](https://img.shields.io/badge/focus-Isaac%20Sim%20%7C%20OpenUSD%20%7C%20Blender-495057?style=flat-square)

</div>

---

## Why this exists

Keeping track of the fast-moving space of 3D scene generation and real-to-sim tools for robotics is challenging. This repository serves as a living reading list and chronological reference map for researchers, developers, and anyone exploring this field. It provides a quick way to look up what exists, when it appeared, what inputs it takes, what outputs it produces, and where to find the corresponding papers, project pages, and code, making it easy to browse the landscape or revisit specific tools one by one.

> **How to read it.** Each row is one tool or paper, listed **oldest → newest**. Click a name for a short page with the summary and why it matters to SceneWeaver. 🔍 means *seen but not yet reviewed in depth*.

| Symbol | Meaning |
|:--|:--|
| 📄 / 🌐 / 💻 / 🔗 | paper / project page / code / other link |
| ✅ | peer-reviewed venue |
| 🧪 | preprint (arXiv) |
| 🏷️ | commercial product |
| 🔍 | seen in a search or inside another page, not yet reviewed |

## The landscape in one picture

```mermaid
flowchart LR
    A[Text prompt] --> S[Scene synthesis<br/>SceneCraft, Holodeck, SceneSmith, SAGE]
    B[Single image] --> R[Image to editable scene<br/>VIGA, SEIG, SceneRig, FIRE3D, ACDC]
    C[Video / photos] --> P[Capture and reconstruction<br/>NuRec, Atlas, Insta360, Splatica]
    D[LiDAR / RGB-D scan] --> L[Scan to structure<br/>RoomPlan, roomform, LiteReality, Hydra]
    S --> U[(Editable scene<br/>JSON / Blender / USD)]
    R --> U
    L --> U
    P --> G[(Splat / mesh)]
    U --> I[Isaac Sim]
    G --> I
```

## Timeline (oldest → newest)

### 2022

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `2022` | **[Hydra](entries/hydra.md)**<br><sub>RSS 2022 (+ IJRR 2024 extension)</sub> | Sensor data (RGB-D / LiDAR + odometry) → Real-time hierarchical 3D scene graph | [📄 paper](http://www.roboticsproceedings.org/rss18/p050.pdf) · [💻 code](https://github.com/MIT-SPARK/Hydra) |
| `06/2022` | **[Apple RoomPlan](entries/roomplan.md)**<br><sub>Apple developer API (WWDC22 session 10127)</sub> | LiDAR-equipped iPhone/iPad scan → Parametric room model (USD/USDZ) with dimensions and object categories | [🌐 site](https://developer.apple.com/augmented-reality/roomplan) |
| `08/12/2022` | **[Phone2Proc](entries/phone2proc.md)**<br><sub>CVPR 2023</sub> | 10-minute phone scan → Distribution of procedurally generated, semantically similar training scenes | [📄 paper](https://arxiv.org/abs/2212.04819) · [💻 code](https://github.com/allenai/phone2proc) |

### 2023

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `12/2023` | **[Holodeck](entries/holodeck.md)**<br><sub>CVPR 2024</sub> | Text prompt → AI2-THOR embodied-AI environment | [📄 paper](https://arxiv.org/abs/2312.09067) |

### 2024

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `03/2024` | **[SceneCraft (Blender code)](entries/scenecraft-blender.md)**<br><sub>arXiv 2024</sub> | Text description → Blender Python script (scene graph -> numeric layout constraints) | [📄 paper](https://arxiv.org/abs/2403.01248) |
| `03/2024` | **[SceneScript](entries/scenescript.md)**<br><sub>ECCV 2024</sub> | Egocentric video (Project Aria glasses) → Structured language commands describing layout and objects | [📄 paper](https://arxiv.org/abs/2403.13064) · [🌐 site](https://www.projectaria.com/scenescript/) |
| `10/2024` | **[SceneCraft (layout-guided)](entries/scenecraft-layout.md)**<br><sub>NeurIPS 2024</sub> | User layout → NeRF-style 3D scene | [📄 paper](https://arxiv.org/abs/2410.09049) |
| `10/2024` | **[ACDC (Digital Cousins)](entries/acdc.md)**<br><sub>arXiv 2024</sub> | Single RGB image → Interactive simulation scene of 'digital cousins' | [📄 paper](https://arxiv.org/abs/2410.07408) |
| `11/2024` | **[Diorama](entries/diorama.md)** 🔍<br><sub>arXiv 2024</sub> | Single view → 3D indoor scene model (zero-shot) | [📄 paper](https://arxiv.org/abs/2411.19492) |

### 2025

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `2025` | **[GRS](entries/grs.md)**<br><sub>CVPR 2025 Workshops</sub> | Single RGB-D observation → Digital-twin simulations with generated robot tasks | [📄 paper](https://openaccess.thecvf.com/content/CVPR2025W/CV2/papers/Zook_GRS_Generating_Robotic_Simulation_Tasks_from_Real-World_Images_CVPRW_2025_paper.pdf) |
| `07/2025` | **[LiteReality](entries/litereality.md)**<br><sub>NeurIPS 2025</sub> | RGB-D room scan → Graphics-ready 3D scene | [📄 paper](https://arxiv.org/abs/2507.02861) · [🌐 site](https://litereality.github.io) |
| `09/2025` | **[SceneWeaver (NeurIPS 2025)](entries/sceneweaver-neurips.md)**<br><sub>NeurIPS 2025</sub> | Instruction → Blender / Isaac Sim scene | [📄 paper](https://arxiv.org/abs/2509.20414) |
| `10/2025` | **[NVIDIA NuRec + smartphone to Isaac Sim](entries/nurec-smartphone.md)**<br><sub>NVIDIA Omniverse NuRec / Isaac Sim</sub> | About 100 overlapping smartphone photos → 3DGUT / Gaussian-splat scene in Isaac Sim (USDZ) | [🌐 site](https://docs.nvidia.com/nurec/index.html) · [🔗 link](https://developer.nvidia.com/blog/reconstruct-a-scene-in-nvidia-isaac-sim-using-only-a-smartphone/) |
| `13/11/2025` | **[Depth Anything 3](entries/depth-anything-3.md)**<br><sub>ICLR 2026</sub> | One or many images → Depth / geometry / camera pose (incl. metric variant) | [📄 paper](https://arxiv.org/abs/2511.10647) · [💻 code](https://github.com/ByteDance-Seed/Depth-Anything-3) |
| `12/2025` | **[DAAAM (Describe Anything, Anywhere, at Any Moment)](entries/daaam.md)**<br><sub>CVPR 2026</sub> | RGB-D video stream → Hierarchical 4D scene graph with natural-language descriptions | [📄 paper](https://arxiv.org/abs/2512.00565) · [🌐 site](https://nicolasgorlo.com/DAAAM_25/) · [💻 code](https://github.com/MIT-SPARK/DAAAM) |
| `12/2025` | **[World Labs Marble to Isaac Sim](entries/marble-isaac.md)**<br><sub>NVIDIA Technical Blog</sub> | Text, image or 3D layout → Gaussian splat + collider mesh for Isaac Sim | [🔗 link](https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble) |

### 2026

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `16/01/2026` | **[VIGA (Vision-as-Inverse-Graphics Agent)](entries/viga.md)**<br><sub>arXiv 2026</sub> | Image → Editable program (Blender), 3D reconstruction/editing | [📄 paper](https://arxiv.org/abs/2601.11109) · [🌐 site](https://fugtemypt123.github.io/VIGA-website) |
| `09/02/2026` | **[SceneSmith](entries/scenesmith.md)**<br><sub>ICML 2026</sub> | Natural-language prompt → Simulation-ready indoor scene | [📄 paper](https://arxiv.org/abs/2602.09153) |
| `10/02/2026` | **[SAGE](entries/sage.md)**<br><sub>CVPR 2026</sub> | Embodied task description → Simulation-ready environments at scale | [📄 paper](https://arxiv.org/abs/2602.10116) · [🌐 site](https://research.nvidia.com/labs/dir/sage/) · [💻 code](https://github.com/NVlabs/sage) |
| `03/2026` | **[NVIDIA GTC 2026 session DLIT81757](entries/gtc26-dlit81757.md)** 🔍<br><sub>NVIDIA GTC 2026 (On-Demand)</sub> | - → - | [🔗 link](https://www.nvidia.com/en-us/on-demand/session/gtc26-dlit81757/) |
| `18/05/2026` | **[Code-as-Room](entries/code-as-room.md)**<br><sub>arXiv 2026</sub> | Top-down room image → Executable Blender code (geometry, materials, lighting) | [📄 paper](https://arxiv.org/abs/2605.18451) · [🌐 site](https://code-as-room.github.io/) · [💻 code](https://github.com/YxuanAr/Code-as-Room) |
| `06/2026` | **[SimFoundry](entries/simfoundry.md)** 🔍<br><sub>arXiv 2026</sub> | Video → Interactive digital twin / cousins for policy learning and evaluation | [📄 paper](https://arxiv.org/abs/2606.28276) |
| `01/06/2026` | **[Thinking in Blender (SEIG)](entries/seig.md)**<br><sub>arXiv 2026</sub> | Single image → Editable Blender program | [📄 paper](https://arxiv.org/abs/2606.02580) |
| `07/2026` | **[RoboSnap](entries/robosnap.md)** 🔍<br><sub>arXiv 2026</sub> | Single RGB image → Simulation-ready scene | [📄 paper](https://arxiv.org/abs/2607.06699) |
| `09/2026` | **[FIRE3D](entries/fire3d.md)**<br><sub>arXiv 2026</sub> | Single RGB image or casual video → Independently editable textured 3D assets in a metric layout (up to 12 instances, under a minute) | [📄 paper](https://arxiv.org/pdf/2609.08848) · [🌐 site](https://xiahongchi.github.io/Fire3D/) · [💻 code](https://github.com/xiahongchi/Fire3D) |
| `01/09/2026` | **[World Labs Atlas](entries/atlas.md)**<br><sub>World Labs (blog + API)</sub> | Text, images, video, 3D (one to dozens of images for reconstruction) → Novel views, point clouds, 3D Gaussian splats; real-to-sim workflows | [🌐 site](https://worldlabs.ai/blog/atlas#explicit-3d-outputs) |
| `25/09/2026` | **[Insta360 Spatial Capture](entries/insta360-spatial.md)**<br><sub>Insta360 app (technical partner: KIRI Engine)</sub> | Up to 2 minutes of 360 video (X4 Air / X5 / X6) → Gaussian-splat scene, cloud-processed (about 40 minutes), shareable link | [🔗 link](https://3dvf.com/en/insta360-cameras-can-capture-the-world-in-3d-here-are-our-spatial-captures/) |
| `10/2026` | **[LiteReality-Agent](entries/literealityagent.md)** 🔍<br><sub>arXiv 2026</sub> | Scan / images of an indoor scene → Interactable 3D indoor scene (persistent scene program) | [📄 paper](https://arxiv.org/abs/2610.01863) |
| `10/2026` | **[AffordCraft](entries/affordcraft.md)** 🔍<br><sub>arXiv 2026</sub> | Single images → Task-ready simulation assets | [📄 paper](https://arxiv.org/abs/2610.06643) |
| `21/10/2026` | **[SceneRig](entries/scenerig.md)**<br><sub>arXiv 2026</sub> | Single RGB image → Editable simulation-ready scene exported as USD (meshes, textures, lights, cameras, collision geometry, physical properties) | [📄 paper](https://arxiv.org/abs/2610.28585) · [🌐 site](https://red-fairy.github.io/SceneRig/) · [💻 code](https://github.com/Red-Fairy/SceneRig) |

### Date to confirm

Creation or release dates for these were not verified. Fill them in `data/entries.yaml` when you have them.

| Date | Name | Input → Output | Links |
|:--|:--|:--|:--|
| `2026` | **[roomform](entries/roomform.md)**<br><sub>Open-source (Apache-2.0)</sub> | Registered indoor point cloud (.ply, ARKit exports, RGB-D reconstructions) → scene.json + scene.glb: walls, openings, classified oriented object boxes, per-object points | [💻 code](https://github.com/johnathanchiu/roomform) |
| `2026` | **[image-blaster](entries/image-blaster.md)**<br><sub>Open-source skill set for Claude Code</sub> | Single image → GLB/OBJ models of dynamic objects, Gaussian splat (.spz) of the static environment, ambient and physics SFX | [💻 code](https://github.com/neilsonnn/image-blaster) |
| `2026` | **[Splatica (and Insta360 partnership)](entries/splatica.md)**<br><sub>Splatica platform</sub> | 3-5 minute 360 video walkthrough (Insta360 X5, Antigravity A1 drone) → Gaussian-splat digital twin with web viewer and exports for Unity, Unreal, Isaac Sim and Omniverse | [🌐 site](https://app.splatica.com/viewer/050b05bd/) · [🔗 link](https://www.insta360.com/blog/enterprise/insta360-splatica-gaussian-splatting-partnership.html) |
| `n/a` | **[Meshy](entries/meshy.md)**<br><sub>Commercial platform / API</sub> | Text, image or conversational prompt → Textured 3D assets (GLB and other formats) | [🌐 site](https://docs.meshy.ai/) |
| `n/a` | **[Tripo](entries/tripo.md)**<br><sub>Commercial platform / API</sub> | Text, image or multiview → 3D model (GLB; USDZ/FBX conversion available) | [🌐 site](https://pkg.go.dev/github.com/vast-enterprise/tripo-cli) |

## Reading backlog

Seen inside other pages but not yet reviewed.

| Name | Where it came from | Link |
|:--|:--|:--|
| HoloScene | Listed in FIRE3D comparisons | [open](https://github.com/xiahongchi/HoloScene) |
| SimRecon | Listed in FIRE3D comparisons | [open](https://arxiv.org/abs/2603.02133) |
| Boxer | Listed in FIRE3D comparisons | [open](https://arxiv.org/abs/2604.05212) |
| EFM3D | Listed in FIRE3D comparisons | [open](https://github.com/facebookresearch/efm3d) |
| ShapeR | Listed in FIRE3D comparisons | [open](https://arxiv.org/abs/2601.11514) |
| SAM 3D Objects | Listed in FIRE3D comparisons | [open](https://ai.meta.com/research/publications/sam-3d-3dfy-anything-in-images/) |
| TRELLIS.2 | Listed in FIRE3D comparisons | [open](https://microsoft.github.io/TRELLIS.2/) |
| Agentic Real2Sim | Seen in search (arXiv 2607.19190) | [open](https://arxiv.org/pdf/2607.19190) |
| Test-Time Spatial Reasoning Using Generative Real-to-Sim (RAI Institute) | Seen in search (2026) | [open](https://rai-inst.com/wp-content/uploads/2026/09/Test-Time-Spatial-Reasoning.pdf) |

## Add or update an entry

1. Edit `data/entries.yaml` (copy any existing block).
2. Run `pip install pyyaml` once, then `python scripts/build.py`.
3. Commit the regenerated `README.md` and `entries/`.

To fill exact arXiv dates automatically, run `python scripts/arxiv_dates.py` (it prints the submission date for every arXiv link in the file).

## Notes on accuracy

- Dates are **dd/mm/yyyy** when the exact day was verified, otherwise **mm/yyyy** or **yyyy** with the reason in each entry's date note.
- Summaries come from abstracts, project pages and READMEs, not full reading of every paper. Treat 🔍 items as leads.
- Many 2026 entries are arXiv preprints that have not been peer reviewed.

<div align="center"><sub>Maintained by <a href="https://github.com/khanshahid2022">@khanshahid2022</a> · University of Manchester · built for revisiting, not for hype.</sub></div>

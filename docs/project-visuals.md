# Portfolio project visuals

The project slides are original evidence-led graphics, not screenshots or clinical images. They use only publicly documented project facts. The carousel contains two 1600 × 900 WebP slides per project, with descriptive alternative text in the corresponding MDX frontmatter. No demo images, datasets, maps, or simulated clinical outputs are used.

| Project | Sources |
|---|---|
| RetinaVessel AI | [Release v1.0.1 model card](https://github.com/simlexx-k/retinavessel-ai/blob/main/docs/model_card_v1.0.1.md). The Dice figures are configuration-level means across three seeds; the parameter count and checkpoint size describe the attached seed-42 artifact. The workflow is a schematic. |
| Maize Edge AI | [Milestone 1 dataset audit](https://github.com/simlexx-k/maize-edge-ai/blob/main/docs/dataset_audit.md), [class counts](https://github.com/simlexx-k/maize-edge-ai/blob/main/results/tables/dataset_class_counts.csv). Counts are inventory values, not trained-model performance. |
| RotorFrontier | [Architecture](https://github.com/simlexx-k/rotorfrontier/blob/main/docs/ARCHITECTURE.md) and [real-world terrain](https://github.com/simlexx-k/rotorfrontier/blob/main/docs/REAL_WORLD_TERRAIN.md). Both diagrams are simplified schematics, not in-game screenshots. |

Regenerate the slides with `python scripts/generate_project_visuals.py` (Pillow and DejaVu Sans fonts required). To replace them with approved screenshots, update the corresponding project's `images`, `imageAlts`, and `image` fields under `src/app/work/projects/`. Use the existing 16:9 format.

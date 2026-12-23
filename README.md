# Mobile FrameCheck

**Find frame-time spikes before they become a shipping problem.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![Godot](https://img.shields.io/badge/Godot-4.8-blue)

![Example frame-time comparison generated from synthetic CSV samples](docs/comparison.svg)

![Three-step workflow: record, analyze, compare](docs/workflow.svg)


An offline, dependency-free frame-time analyzer for developers testing Godot games on mobile hardware. It is a small initial release, not a performance improvement guarantee.

## What is it for?

Average FPS can hide noticeable stutter. FrameCheck shows frame-duration percentiles, worst-frame duration and the share of frames missing your target budget. Compare the same scene before and after a graphics change, then inspect whether the result improves smoothness rather than just averages. This tool helps identify symptoms; it does not diagnose GPU or CPU causes on its own.

## Quick start

Clone or download this repository, then run the examples from the repository root.

Requires Python 3.9+. No cloud API, telemetry or account.

    python framecheck.py examples/before.csv --target 60
    python framecheck.py examples/before.csv --compare examples/after.csv --target 60
    python -m unittest discover -s tests -v

The input has a header `frame_ms`, with one positive finite duration in milliseconds per row. Sample CSVs are synthetic, not benchmark data.

Metrics include average FPS from total elapsed frame time, median, nearest-rank p95/p99, worst frame, and frames exceeding the chosen budget. The comparison expresses frame-time and FPS changes separately; negative frame-time changes are faster. It does not claim GPU time, thermal throttling, or performance on a phone solely from a headless run.

## Godot recording example

The minimal Godot 4 demo in `godot-demo/` records monotonic elapsed time between `_process` callbacks, skips the warm-up, and writes `user://framecheck.csv` after 300 samples. Use a separate test scene; run the scene on your actual target device for useful results. In a real project, attach the recorder to a node and copy its CSV after recording. The collector measures callback intervals, not isolated GPU rendering time. No data is transmitted. The sample is not integrated into any game.

For reproducible comparisons, use the same build, resolution, graphical settings, scene, path, target FPS, device and thermal conditions. Record several runs and preserve metadata separately; avoid making comparison claims from different workloads.

## Português (Brasil)

O Mobile FrameCheck ajuda desenvolvedores a medir a estabilidade dos quadros em jogos Godot. Grave os tempos com o exemplo GDScript, leve o CSV ao Python e compare antes/depois na mesma cena e aparelho. A imagem acima usa dados de exemplo sintéticos. Não representa um teste real de desempenho do celular.

## Development status

Initial release; Python tests and headless smoke test recorded separately. On-device Android/POCO testing is not yet completed. Contributions welcome: Android recording guidance, CSV validation, docs and reproducible test fixtures.

Created with AI assistance (ChatGPT). No claim of prior external contributions, dependents, users, downloads, or endorsement by Godot or Anthropic. Independent of any private game project.

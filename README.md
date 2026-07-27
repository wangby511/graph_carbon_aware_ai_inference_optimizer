# Graph Carbon Aware AI Inference Optimizer

Research prototype for carbon-aware heterogeneous AI inference scheduling.

Problem:
How can graph-based inference workloads be assigned across accelerators while balancing latency, energy, and carbon cost?

Methods:
- Baseline: latency-first placement
- Improved: carbon-aware multi-objective optimizer

Run:
python experiments/run_experiment.py

Disclaimer:
Research prototype using synthetic workloads.

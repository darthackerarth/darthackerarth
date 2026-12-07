[English](README.md) · [Português](README.pt-BR.md)

# NetVision

**Design phase** · Arthur Moreira

Estimate indoor Wi-Fi coverage from a fictional floor plan.

## Proposed architecture

`2D/3D floor plan → AP inventory → attenuation model → heatmap`

Requirements — equipment profiles, channels, coverage reports.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Move one AP and compare estimated signal behind the same wall.

**Learning objective** — Estimate indoor Wi-Fi coverage from a fictional floor plan.

Use synthetic data and owned lab resources. Record results after validation.

The importer accepts a fictional floor plan and its scale. A geometry module produces 2D/3D surfaces with material labels. A radio module combines AP profiles, channel choices and obstacle losses. The report compares scenarios at the same scale and records assumptions. A separate radio adapter leaves room to study other wireless technologies later.

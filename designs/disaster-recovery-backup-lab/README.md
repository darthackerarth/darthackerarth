[English](README.md) · [Português](README.pt-BR.md)

# Disaster Recovery & Backup Lab

**Design phase** · Arthur Moreira

Measure recovery against explicit service objectives.

## Proposed architecture

`Fixture → 3-2-1 backup → isolated restore`

Requirements — snapshots, restore tests, RPO/RTO.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Compare the restored checksum, recovery duration and last recoverable timestamp.

**Learning objective** — Measure recovery against explicit service objectives.

Use synthetic data and owned lab resources. Record results after validation.

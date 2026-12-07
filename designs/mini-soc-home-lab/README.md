[English](README.md) · [Português](README.pt-BR.md)

# Mini SOC Home Lab

**Design phase** · Arthur Moreira

Trace a benign event from collection to analyst review.

## Proposed architecture

`Synthetic logs → Wazuh → analyst queue`

Requirements — telemetry, detection rules, event analysis.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Replay a synthetic service-stop event and reconcile the alert with its source.

**Learning objective** — Trace a benign event from collection to analyst review.

Use synthetic data and owned lab resources. Record results after validation.

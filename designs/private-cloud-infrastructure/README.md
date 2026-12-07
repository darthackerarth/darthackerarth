[English](README.md) · [Português](README.pt-BR.md)

# Private Cloud Infrastructure

**Design phase** · Arthur Moreira

Isolate locally provisioned workloads and their volumes.

## Proposed architecture

`Local provisioner → isolated workloads → storage`

Requirements — access control, quotas, isolated networks.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Verify that each test tenant can attach only its assigned volume.

**Learning objective** — Isolate locally provisioned workloads and their volumes.

Use synthetic data and owned lab resources. Record results after validation.

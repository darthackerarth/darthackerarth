[English](README.md) · [Português](README.pt-BR.md)

# openDCIM Dashboard Design

**Design phase** · Arthur Moreira

Summarize rack occupancy, power and available capacity.

## Proposed architecture

`Synthetic rack inventory → capacity model → dashboard`

Requirements — assets, IP inventory, topology, power budget.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Reconcile totals with a fictional rack and report missing asset measurements.

**Learning objective** — Summarize rack occupancy, power and available capacity.

Use synthetic data and owned lab resources. Record results after validation. This design is original. Review the upstream license before incorporating any openDCIM component.

The first proposed integration uses a read-only export with synthetic rack, server, switch and router records. Missing power readings remain unknown in the capacity calculation. The MIT license here covers the original design. Review upstream GPLv3 terms and attribution before distributing any upstream components. [openDCIM](https://github.com/opendcim/openDCIM/blob/master/README.md)

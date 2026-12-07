[English](README.md) · [Português](README.pt-BR.md)

# DomainLab

**Design phase** · Arthur Moreira

Review how group membership changes access and audit records.

## Proposed architecture

`AD groups → GPO → client → audit log`

Requirements — Kerberos concepts, access review, hardening.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Remove a synthetic user from a group and verify effective access after sign-in.

**Learning objective** — Review how group membership changes access and audit records.

Use synthetic data and owned lab resources. Record results after validation.

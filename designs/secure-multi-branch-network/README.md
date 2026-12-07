[English](README.md) · [Português](README.pt-BR.md)

# Multi-branch WAN

**Design phase** · Arthur Moreira

Connect two fictional branches while isolating public services.

## Proposed architecture

`Branch LAN → IPsec WAN → DMZ`

Requirements — OSPF, IPsec, ACL, SSH, AAA, syslog.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Verify branch-to-service reachability and a corresponding audit event.

**Learning objective** — Connect two fictional branches while isolating public services.

Use synthetic data and owned lab resources. Record results after validation.

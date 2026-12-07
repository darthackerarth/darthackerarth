[English](README.md) · [Português](README.pt-BR.md)

# NetLab

**Design phase** · Arthur Moreira

Organize departments into VLANs and preserve connectivity after one uplink fails.

## Proposed architecture

`Packet Tracer → VLAN trunks → inter-VLAN routing → OSPF edge`

Requirements — IPv4 plan, DHCP/DNS, NAT, ACL, redundant uplinks.

## Implementation plan

1. Prepare a fictional inventory and define the expected outcome for the scenario below.
2. Build the smallest fixture that exercises the proposed path. Record configuration choices and sanitized observations.
3. Compare permitted and denied flows before and after an uplink outage.

**Learning objective** — Organize departments into VLANs and preserve connectivity after one uplink fails.

Use synthetic data and owned lab resources. Record results after validation.

[English](README.md) · [Português](README.pt-BR.md)

# NetLab

**Fase de design** · Arthur Moreira

Organizar departamentos em VLANs e manter conectividade após falha de um uplink.

## Arquitetura proposta

`Packet Tracer → VLAN trunks → inter-VLAN routing → OSPF edge`

Requisitos — plano IPv4, DHCP/DNS, NAT, ACL, uplinks redundantes.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Comparar fluxos permitidos e bloqueados antes e depois da queda de um uplink.

**Objetivo de aprendizado** — Organizar departamentos em VLANs e manter conectividade após falha de um uplink.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

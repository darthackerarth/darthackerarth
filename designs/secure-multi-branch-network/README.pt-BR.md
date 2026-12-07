[English](README.md) · [Português](README.pt-BR.md)

# Multi-branch WAN

**Fase de design** · Arthur Moreira

Conectar duas filiais fictícias isolando os serviços públicos.

## Arquitetura proposta

`Branch LAN → IPsec WAN → DMZ`

Requisitos — OSPF, IPsec, ACL, SSH, AAA, syslog.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Verificar acesso da filial ao serviço e o evento de auditoria correspondente.

**Objetivo de aprendizado** — Conectar duas filiais fictícias isolando os serviços públicos.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

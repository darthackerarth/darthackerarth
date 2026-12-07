[English](README.md) · [Português](README.pt-BR.md)

# Secure Linux Server

**Fase de design** · Arthur Moreira

Manter um serviço HTTPS com configuração recuperável.

## Arquitetura proposta

`Ubuntu/Debian → firewall → Nginx/HTTPS`

Requisitos — hardening SSH, permissões, atualizações, logs, backup.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Restaurar a configuração web e verificar HTTPS e as permissões previstas.

**Objetivo de aprendizado** — Manter um serviço HTTPS com configuração recuperável.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

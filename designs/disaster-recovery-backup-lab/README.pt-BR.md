[English](README.md) · [Português](README.pt-BR.md)

# Disaster Recovery & Backup Lab

**Fase de design** · Arthur Moreira

Medir a recuperação em relação a objetivos explícitos.

## Arquitetura proposta

`Fixture → 3-2-1 backup → isolated restore`

Requisitos — snapshots, testes de restauração, RPO/RTO.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Comparar checksum restaurado, duração da recuperação e último instante recuperável.

**Objetivo de aprendizado** — Medir a recuperação em relação a objetivos explícitos.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

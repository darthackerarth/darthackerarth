[English](README.md) · [Português](README.pt-BR.md)

# DomainLab

**Fase de design** · Arthur Moreira

Analisar como grupos afetam acesso e registros de auditoria.

## Arquitetura proposta

`AD groups → GPO → client → audit log`

Requisitos — conceitos de Kerberos, revisão de acessos, hardening.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Remover um usuário sintético do grupo e verificar acesso efetivo após novo login.

**Objetivo de aprendizado** — Analisar como grupos afetam acesso e registros de auditoria.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

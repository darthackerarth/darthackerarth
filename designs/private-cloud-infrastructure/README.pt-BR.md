[English](README.md) · [Português](README.pt-BR.md)

# Private Cloud Infrastructure

**Fase de design** · Arthur Moreira

Isolar cargas provisionadas localmente e seus volumes.

## Arquitetura proposta

`Local provisioner → isolated workloads → storage`

Requisitos — controle de acesso, cotas, redes isoladas.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Verificar que cada ambiente de teste consegue anexar apenas o volume atribuído.

**Objetivo de aprendizado** — Isolar cargas provisionadas localmente e seus volumes.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

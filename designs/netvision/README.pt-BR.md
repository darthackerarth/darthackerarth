[English](README.md) · [Português](README.pt-BR.md)

# NetVision

**Fase de design** · Arthur Moreira

Estimar cobertura Wi-Fi em uma planta fictícia.

## Arquitetura proposta

`2D/3D floor plan → AP inventory → attenuation model → heatmap`

Requisitos — perfis de equipamentos, canais, relatórios de cobertura.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Mover um AP e comparar o sinal estimado atrás da mesma parede.

**Objetivo de aprendizado** — Estimar cobertura Wi-Fi em uma planta fictícia.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação.

A importação recebe uma planta fictícia e sua escala. O módulo de geometria produz superfícies 2D/3D com materiais identificados. O módulo de rádio combina perfis de APs, canal e perdas por obstáculo. O relatório compara cenários com a mesma escala e registra as premissas. Um adaptador de rádio separado permite estudar outras tecnologias sem fio depois.

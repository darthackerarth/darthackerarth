[English](README.md) · [Português](README.pt-BR.md)

# openDCIM Dashboard Design

**Fase de design** · Arthur Moreira

Resumir ocupação de racks, energia e capacidade disponível.

## Arquitetura proposta

`Synthetic rack inventory → capacity model → dashboard`

Requisitos — ativos, inventário IP, topologia, orçamento de energia.

## Plano de implementação

1. Preparar inventário fictício e definir o resultado esperado para o cenário abaixo.
2. Montar o menor cenário que exercite o caminho proposto. Registrar configuração e observações sanitizadas.
3. Conferir os totais de um rack fictício e indicar medições ausentes.

**Objetivo de aprendizado** — Resumir ocupação de racks, energia e capacidade disponível.

Usar apenas dados sintéticos e recursos próprios de laboratório. Registrar resultados após a validação. Este design é original. Consultar a licença upstream antes de incorporar qualquer componente openDCIM.

A primeira integração proposta usa uma exportação somente leitura com registros sintéticos de racks, servidores, switches e roteadores. Ausência de medição de potência permanece desconhecida no cálculo de capacidade. A licença MIT deste diretório cobre o design original. Verificar os termos GPLv3 e as atribuições do upstream antes de distribuir componentes. [openDCIM](https://github.com/opendcim/openDCIM/blob/master/README.md)

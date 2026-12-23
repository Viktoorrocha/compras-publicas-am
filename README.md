# Compras Públicas no Amazonas — Pipeline PNCP

Projeto de Engenharia de Dados com dados reais de compras públicas do Amazonas, usando a API pública do PNCP (Portal Nacional de Contratações Públicas).

## Pergunta do projeto

Quem compra, o que compra, de qual fornecedor e por quanto nas compras públicas do Amazonas?

## Objetivo

Construir um pipeline simples, passo a passo:

1. Extrair dados reais do PNCP.
2. Guardar o dado original sem alterar.
3. Limpar e padronizar os dados.
4. Criar tabelas de análise por órgão, fornecedor, município e valor.
5. Testar a qualidade dos dados.
6. Documentar cada decisão.

## Estrutura

- `data/raw`: dados originais extraídos da fonte.
- `data/processed`: dados limpos e prontos para análise.
- `notebooks`: exploração e entendimento dos dados.
- `src`: código do pipeline.
- `docs`: anotações e decisões do projeto.

## Fonte dos dados

PNCP — Portal Nacional de Contratações Públicas.

## Status

Em construção, passo a passo.
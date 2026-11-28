# Painel OSS — versão de demonstração

> ⚠️ **Todos os dados deste repositório são fictícios.** Unidades, OSS, contratos, CNES, CNPJ, nº SEI e valores foram gerados por script (`scripts/gerar_dados_ficticios.py`). As cidades servem só para posicionar os pontos no mapa.

Painel web para acompanhar unidades de saúde geridas por **Organizações Sociais de Saúde (OSS)**: situação financeira (déficit/superávit), despesas por item, descontos, entrega das prestações de contas, projeção de repasses e cumprimento de metas de produção.

Esta é uma cópia do MVP que desenvolvi no trabalho, com a mesma interface e as mesmas regras de análise, mas lendo um arquivo de dados inventado em vez das planilhas reais.

## O que tem

**Financeiro**
- **Visão do diretor** — resumo em uma frase, unidades que pedem ação (com sugestão), projeção do ano e mapa dos 12 meses
- **Visão geral** — quantas unidades estão no vermelho, evolução mês a mês, situação mais grave
- **Unidades** — cartões ou tabela, filtros e ordenação; ficha de cada unidade com gráficos, maiores gastos e tabela mês a mês
- **Despesas por item** — peso de cada despesa no orçamento, comparação entre unidades parecidas (mesmo tipo e porte)
- **Descontos**, **Entregas** (prazo das prestações de contas) e **Projeção** de repasses
- **Modo apresentação** para reuniões com uma unidade

**Produção**
- Mapa das unidades, metas cumpridas, ranking por indicador e leitos de sazonalidade

Tema claro/escuro, foco em acessibilidade (letra grande, contraste, textos explicativos) e nenhuma soma de valores entre unidades diferentes (cada uma tem orçamento próprio).

## Stack

React 18 · Vite · Chart.js · Leaflet (OpenStreetMap). Na versão real, os dados vêm do Google Sheets via Sheets API com login Google e controle de acesso por perfil; aqui o modo `local` lê `public/dados-local.json`.

## Rodar

```bash
npm install
npm run dev          # http://localhost:5173
```

Gerar outro conjunto de dados fictícios:

```bash
python scripts/gerar_dados_ficticios.py 123   # 123 = semente aleatória
```

## Publicar no GitHub Pages

Settings → Pages → Source: **GitHub Actions**. Cada push na `main` publica o site.

---
Desenvolvido por **Bárbara Silva**.

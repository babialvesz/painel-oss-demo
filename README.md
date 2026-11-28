# 📊 Painel OSS — Acompanhamento de Unidades de Saúde

> ⚠️ **Versão de demonstração com dados 100% fictícios.**
> Unidades, OSS, contratos, CNES, CNPJ, nº SEI e valores foram gerados por script. Nenhum número corresponde a dados reais.

Painel web para gestores públicos acompanharem as **unidades de saúde geridas por Organizações Sociais de Saúde (OSS)**: hospitais, UPAs e UPAEs. Ele junta num só lugar a situação financeira (déficit/superávit), as despesas por item, os descontos, a entrega das prestações de contas, a projeção de repasses e o cumprimento das metas de produção.

Este projeto é um MVP que desenvolvi para uso interno. Esta cópia mantém a mesma interface e as mesmas regras de análise, mas lê um arquivo de dados inventado em vez das planilhas reais.

![Visão do diretor](docs/img/diretor.png)

<!-- Para mostrar o vídeo aqui: edite este README no GitHub, arraste o arquivo .mp4 para esta linha e salve. -->

## 🎯 O problema

As prestações de contas das unidades chegam em planilhas separadas, uma por unidade, com dezenas de itens de despesa por mês. Responder perguntas simples, como *"quais unidades estão no vermelho há meses?"* ou *"onde essa unidade gasta mais que as parecidas com ela?"*, exigia abrir planilha por planilha.

O painel responde isso em segundos e foi pensado para quem não é da área técnica: **letra grande, bom contraste, frases explicativas e nenhum jargão desnecessário**.

## ✨ Funcionalidades

### Financeiro
| Tela | O que mostra |
|---|---|
| **Visão do diretor** | Resumo em uma frase, 4 números-chave, lista de *unidades que pedem ação* (com motivo e sugestão), projeção de quantas fecham o ano em déficit e mapa dos 12 meses |
| **Visão geral** | Quantas unidades estão em déficit, superávit e alerta; evolução mês a mês; situação mais grave |
| **Unidades** | Cartões ou tabela com filtros, busca e ordenação. Ficha da unidade com gráficos, maiores gastos, gastos que mais oscilaram e tabela mês a mês |
| **Despesas por item** | Peso de cada despesa no orçamento ("de cada R$ 100 gastos, quanto vai para…") e comparação com unidades parecidas (mesmo tipo e porte) |
| **Descontos** | Descontos, devoluções e compensações por unidade, objeto contratual e mês |
| **Entregas** | Prazo das prestações de contas: no prazo, com atraso, pendentes, ranking de quem mais atrasa |
| **Projeção** | Repasse projetado × pago, por competência e semana de pagamento |
| **Modo apresentação** | Tela limpa para reuniões com uma unidade só |

### Produção
| Tela | O que mostra |
|---|---|
| **Início** | Mapa interativo das unidades, colorido por metas cumpridas |
| **Metas** | Metas cumpridas × não cumpridas mês a mês |
| **Unidades / Indicadores** | Desempenho por unidade e ranking por indicador |
| **Sazonalidade** | Leitos extras e reforço de RH abertos no período de sazonalidade |

**Também:** tema claro e escuro, filtros globais (ano, período, tipo, porte), endereço próprio para cada tela e layout adaptado ao celular.

<table>
  <tr>
    <td><img src="docs/img/visao-geral.png" alt="Visão geral"></td>
    <td><img src="docs/img/despesas-por-item.png" alt="Despesas por item"></td>
  </tr>
  <tr>
    <td><img src="docs/img/entregas.png" alt="Entregas"></td>
    <td><img src="docs/img/tema-escuro.png" alt="Unidades no tema escuro"></td>
  </tr>
</table>

## 🧠 Regras de análise

- **Cada unidade tem orçamento próprio**, então o painel **nunca soma valores de unidades diferentes**. A visão da rede usa contagens ("7 de 24 em déficit") e percentuais.
- **Resultado** = receitas operacionais − despesas operacionais (antes das provisões).
- **Alerta** = unidade no vermelho há 3 meses ou mais.
- **Unidades parecidas** = mesmo tipo (hospital, UPA, UPAE) e mesmo porte.
- **Projeção do ano** = acumulado + média mensal nos meses que faltam, em dois cenários (média do ano e dos últimos 3 meses), o que gera uma **faixa**, não um número único.
- Meses com poucas prestações de contas aparecem como incompletos e ficam fora das médias.

## 🛠️ Stack

| Camada | Tecnologia |
|---|---|
| Front-end | React 18, Vite |
| Gráficos | Chart.js |
| Mapa | Leaflet + OpenStreetMap |
| Dados (produção) | Google Sheets API, com login Google e perfis de acesso por gerência |
| Dados (esta demo) | `public/dados-local.json`, gerado por Python |
| Publicação | GitHub Actions → GitHub Pages |

### Como funciona na versão real

```
Planilhas das unidades ──(Apps Script, diário)──▶ Base consolidada (Google Sheets)
                                                        │
                                  Sheets API + login Google do usuário
                                                        ▼
                                          App React (só leitura, sem exportação)
```

O acesso é controlado pelas permissões da própria planilha e por uma aba de perfis: cada pessoa vê só as áreas da sua gerência. Não existe botão de exportar, para os dados não saírem desse controle.

**Próximos passos do projeto real:** banco de dados próprio, extração automática dos relatórios mensais das unidades com n8n e um LLM local (Ollama) para ler os textos livres.

## 🚀 Rodar localmente

```bash
npm install
npm run dev        # http://localhost:5173
```

Gerar outro conjunto de dados fictícios:

```bash
python scripts/gerar_dados_ficticios.py 123    # 123 = semente aleatória
```

## 📁 Estrutura

```
src/
├── telas/          # uma tela por arquivo (financeiro, producao/, apresentacao/)
├── components/     # cartões, gráficos, mapa, filtros, layout
├── services/       # leitura e tratamento de cada fonte (base, descontos, entregas, projeção…)
├── utils/          # cálculos e regras de análise
└── contexto/       # filtros globais (React Context)
scripts/
└── gerar_dados_ficticios.py
```

---

Desenvolvido por **Bárbara Silva** · [LinkedIn](https://www.linkedin.com/in/SEU-PERFIL)

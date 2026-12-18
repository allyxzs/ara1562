<p align="center"><img src="assets/demo.gif" alt="ARA 1562 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1562 logo" width="120"></p>

# ARA 1562 — Rastreador de Faturas em Disputa

**Baldes de envelhecimento para faturas não pagas: quanto devem, há quanto tempo, e o próximo passo educado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1562/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1562 organiza as faturas que você fornece em baldes de envelhecimento (a vencer, 1–30, 31–60, 61–90, 90+ dias), soma valores abertos/em disputa/atrasados, calcula a idade média ponderada por valor e sugere um próximo passo por fatura — lembrete amigável, aviso formal, negociação de parcelamento, pacote de evidências para disputas ou orientação profissional para dívidas antigas. Ele nunca contata ninguém; só organiza os seus registros.

- Cinco colunas de baldes de envelhecimento que enchem com o valor em risco
- Valor em disputa separado do valor simplesmente atrasado
- Lista priorizada de próximos passos, educada e documentada
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1562](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1562 demo
./bin/ara1562 track exemplo/faturas.json
./bin/ara1562 grafico assets/grafico.svg
./bin/ara1562 serve   # http://127.0.0.1:15620
make check
```

## Demo determinística

```text
ARA 1562 — Invoice Dispute Tracker (demo, 2026-12-18)
- current                            current      BRL 3,200
- 1-30 days                          open         BRL 5,400
- 31-60 days                         open         BRL 7,800
- 61-90 days                         open         BRL 0
- 90+ days                           open         BRL 11,700
6 invoices · open BRL 28,100 · overdue BRL 24,900 · disputed BRL 17,400 · weighted age 86 days
k_open: BRL 28,100
k_overdue: BRL 24,900
k_disputed: BRL 17,400
k_age: 86
```

## Entrada de exemplo

[`exemplo/faturas.json`](exemplo/faturas.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1562","porta":15620}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/track` | análise principal (corpo JSON como o exemplo) |

## Testes

```bash
make check
```

Os testes cobrem o núcleo, erros, gráfico determinístico, a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES, seletor, preferência salva, inglês padrão) e os três READMEs se linkando.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:15620`, sem rede externa, sem CDN, sem telemetria, sem conta. Seus dados ficam nos seus arquivos e neste processo.

## Limites honestos

Limites jurídicos honestos: organizador local dos seus próprios registros de faturas. NÃO é consultoria jurídica, não cobra dívidas, não contata devedores e não substitui advogado, contador, juizado ou órgão oficial de defesa do consumidor. Regras de cobrança, juros, protesto e prescrição variam por jurisdição — use apenas passos lícitos, documentados e sem assédio, e busque orientação profissional para valores disputados ou antigos.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.

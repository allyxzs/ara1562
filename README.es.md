<p align="center"><img src="assets/demo.gif" alt="ARA 1562 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1562 logo" width="120"></p>

# ARA 1562 — Rastreador de Facturas en Disputa

**Cubetas de antigüedad para facturas impagas: cuánto deben, desde cuándo, y el próximo paso amable.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1562/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1562 organiza las facturas que aportas en cubetas de antigüedad (por vencer, 1–30, 31–60, 61–90, 90+ días), suma importes abiertos/en disputa/atrasados, calcula la edad media ponderada por valor y sugiere un próximo paso por factura: recordatorio amable, aviso formal, negociación de plan de pagos, paquete de evidencias para disputas u orientación profesional para deudas viejas. Nunca contacta a nadie; solo organiza tus registros.

- Cinco columnas de cubetas de antigüedad que se llenan con el importe en riesgo
- Importe en disputa separado del simplemente atrasado
- Lista priorizada de próximos pasos, amable y documentada
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código

## Interfaz

![ARA 1562](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1562 demo
./bin/ara1562 track exemplo/faturas.json
./bin/ara1562 grafico assets/grafico.svg
./bin/ara1562 serve   # http://127.0.0.1:15620
make check
```

## Demo determinista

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

## Entrada de ejemplo

[`exemplo/faturas.json`](exemplo/faturas.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1562","porta":15620}` — verificación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/track` | análisis principal (cuerpo JSON como el ejemplo) |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo, errores, gráfico determinista, la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES, selector, preferencia guardada, inglés predeterminado) y los tres README enlazándose.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:15620`, sin red externa, sin CDN, sin telemetría, sin cuenta. Tus datos quedan en tus archivos y en este proceso.

## Límites honestos

Límites jurídicos honestos: organizador local de tus propios registros de facturas. NO es asesoría jurídica, no cobra deudas, no contacta deudores y no sustituye a un abogado, contador, juzgado u organismo oficial de defensa del consumidor. Las reglas de cobro, intereses, protesto y prescripción varían por jurisdicción: usa solo pasos lícitos, documentados y sin acoso, y busca orientación profesional para importes disputados o viejos.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.

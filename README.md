# Trading Bot Prototype

> **Qué hace:** Prototipo FastAPI de análisis de mercado, señales, historial y proyecciones de riesgo.
> **Arranque local:** configura credenciales de Testnet/Telegram y revisa las advertencias de seguridad; luego `python -m pip install -r requirements.txt` → `uvicorn server:app --host 127.0.0.1 --port 8000`.
> **Resultado:** Experimento de software, no un producto financiero ni un sistema listo para producción.


Experimental Python project that combines a FastAPI service, market-data analysis, SQLite trade history, and Telegram notifications. The exchange adapter in `bot.py` is configured with Binance Futures Testnet URLs.

**This is an experimental software project, not an investment product or a production-ready trading system. Do not use it with real funds.**

## Current components

| File | Responsibility |
|---|---|
| `bot.py` | Exchange integration, candle retrieval, SMA/RSI calculations, signal evaluation, and risk projections. |
| `server.py` | FastAPI endpoints, service state, SQLite history, and trade-approval flow. |
| `telegram_notifier.py` | Telegram notification helpers. |
| `index.html` | Browser interface served by the API. |
| `simulate.py` | Simulation-related entry point. |
| `test_telegram.py` | Telegram notification test material. |
| `requirements.txt` | Python dependencies. |
| `Procfile` | Process declaration used by the hosting setup. |

## Analysis implemented

- Simple moving average (SMA) and relative strength index (RSI) calculations.
- Signal evaluation using hourly and four-hour market data.
- Configurable capital input and estimated stop-loss/take-profit projections.
- A trade approval flow and SQLite history.
- Telegram notifications for selected system events.

These features describe the code currently present; they are not evidence of profitable or reliable trading performance.

## Browser session

The access key entered in the browser is kept in `sessionStorage` for the current tab only. Closing the tab clears the stored browser value.

## Security configuration

The API now reads `API_KEY_SECURE` from the environment and rejects protected requests when it is missing. CORS uses the explicit `CORS_ALLOWED_ORIGINS` list instead of a wildcard. Telegram notifications read `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` from the environment.

Copy `.env.example` to `.env` and set real values locally. Never commit `.env`. **Rotate the previously committed API and Telegram credentials before reuse**: removing them from the current code does not remove historical Git commits.


## Setup

Install the dependencies listed in `requirements.txt` in an isolated Python environment. Configure testnet and notification credentials through environment variables; never commit real keys, tokens, or `.env` files.

Review `server.py`, `bot.py`, and the hosting configuration before starting the service. Do not expose the API to the public internet in its current state.

## Disclaimer

This repository is for software experimentation and learning. Market indicators and example risk calculations are not financial advice and do not guarantee outcomes.

---

## Pruebas y despliegue

El repositorio incluye `test_telegram.py` como comprobación auxiliar. No se encontró una suite integral conectada a un comando de test. La prueba de notificaciones puede depender de credenciales externas; no publiques tokens para ejecutarla.

No despliegues este servicio públicamente hasta resolver las advertencias de autenticación, CORS y protección de órdenes indicadas arriba.

## Automated tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The unit tests exercise SMA/RSI boundary cases and the risk projection calculations. They do not connect to an exchange or submit orders. The existing `test_telegram.py` remains a separate integration check that may require Telegram credentials.


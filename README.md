# Trading Bot Prototype

> **Qué hace:** Prototipo FastAPI para analizar datos de mercado, generar señales técnicas y mostrar controles de operación orientados a Binance Futures Testnet.
> **Arranque local:** configura las variables de `.env`; después ejecuta `python -m pip install -r requirements.txt` → `uvicorn server:app --host 127.0.0.1 --port 8000`.
> **Qué demuestra:** Integración de datos de mercado, cálculos SMA/RSI, proyección de riesgo, API y notificaciones; no demuestra rentabilidad ni está listo para producción.

## Alcance

El proyecto reúne una API FastAPI, una interfaz web y módulos de análisis:

| Archivo | Responsabilidad |
|---|---|
| `server.py` | API, estado del servicio, controles y registro SQLite. |
| `bot.py` | Cliente de mercado, cálculo de indicadores y evaluación de señales. |
| `telegram_notifier.py` | Notificaciones por Telegram. |
| `index.html` | Panel web que solicita la clave de API al operador. |
| `simulate.py` | Utilidades de simulación. |
| `tests/test_bot_logic.py` | Pruebas unitarias offline de indicadores y señales. |
| `test_telegram.py` | Comprobación auxiliar de notificaciones. |
| `requirements.txt` | Dependencias Python. |
| `.env.example` | Plantilla de configuración sin credenciales reales. |

## Configuración

Crea tu archivo local de entorno:

```bash
cp .env.example .env
```

Completa los valores localmente. Configura una clave aleatoria para `API_KEY_SECURE`, el origen permitido en `CORS_ALLOWED_ORIGINS` y las credenciales de Binance Testnet y Telegram cuando vayas a utilizar esas funciones.

**Nunca subas `.env` al repositorio.** Está excluido por `.gitignore`; usa únicamente valores ficticios en documentación o ejemplos.

## Ejecución local

Con Python instalado y `.env` configurado:

```bash
python -m pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```

Abre [http://127.0.0.1:8000](http://127.0.0.1:8000). El panel pide la clave definida en `API_KEY_SECURE` y la conserva solo en `sessionStorage` hasta cerrar la pestaña.

## Pruebas automatizadas

Desde la raíz:

```bash
python -m unittest discover -s tests -v
```

La suite usa datos simulados para cubrir ausencia de datos, cálculo de precios gatillo y señales alcista/bajista. No consulta exchanges ni envía órdenes. `test_telegram.py` es una comprobación de integración separada y puede requerir credenciales.

## Seguridad

- El backend rechaza solicitudes protegidas si `API_KEY_SECURE` no está configurada o no coincide.
- CORS acepta solo los orígenes enumerados en `CORS_ALLOWED_ORIGINS`; el valor local predeterminado apunta a localhost.
- Las claves de Binance Testnet y Telegram se leen desde variables de entorno; no hay valores de respaldo en el código actual.
- En versiones anteriores de este repositorio se incluyeron credenciales en el historial de Git. **Revoca y genera nuevamente cualquier token o clave que haya sido utilizado antes de volver a usar el servicio.** Eliminar los valores del código actual no los borra de los commits antiguos.
- No expongas el servicio a Internet ni habilites operaciones con fondos reales sin una revisión independiente de autenticación, autorización, gestión de órdenes y controles de riesgo.

## Disclaimer

Proyecto de experimentación y aprendizaje. Las señales e indicadores no son una estrategia validada, no garantizan resultados y no constituyen asesoramiento financiero.

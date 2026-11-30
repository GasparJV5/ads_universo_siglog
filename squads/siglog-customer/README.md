# Squad 06 — `siglog-customer` (CRM, SAC & Portal do Cliente)

Módulo integrante da plataforma **SIG-Log** (ADS 4º Período — Análise de Sistemas II / Universo).
Equipe **Student Help**: Anthony William, Edson Guilherme, Fellipe José e Juan Pablo.

## Sistema no ar (para avaliação)
| O quê | Endereço |
| --- | --- |
| Portal | https://siglog-customer.pages.dev |
| API (Swagger) | https://siglog-customer-api.onrender.com/docs |
| Repositório de origem do squad | https://github.com/Anthonywilliam0102/siglog-customer (release `v1.0.0`) |

> A API roda em plano gratuito que hiberna: o primeiro acesso pode levar cerca de 1 minuto.
> Entre com **Criar conta** (e-mail fictício, senha com 8 caracteres) ou **Entrar com GitHub**; contas novas são de cliente.

## Informações do Módulo
- **Bounded Context:** CRM, SAC & Portal do Cliente
- **Persistência Oficial:** PostgreSQL (container local; Supabase na versão publicada) — ver `docs/13_banco_de_dados.md` e `docs/adr/`
- **Porta Padrão (Dev):** `8006` (`APP_PORT`; dentro do container a API escuta em `8000`)
- **Eventos Publicados (oficiais):** `PedidoCriado`, `EntregaAvaliada`
- **Eventos locais:** `CotacaoSolicitada`, `ChamadoAberto`, `SinistroReclamado`, `ClienteNotificado`
- **Eventos Consumidos (previstos):** `CargaRecebidaNoCD`, `ViagemIniciada`, `SensorTemperaturaAlerta`, `CTeEmitido`,
  `SinistroRegistrado` — consumidores ainda **não implementados** (ver `docs/06_events.md`)
- **Stack:** Python 3.11, FastAPI, OpenAPI 3.0, RabbitMQ (Outbox), PostgreSQL, Docker, pytest (≥ 75%), Flake8/Black, Trivy,
  OpenTelemetry + Prometheus + Jaeger + Grafana e K6. Front em React + Vite (`frontend/`).

## Como executar
```bash
cp .env.example .env
docker compose up -d --build          # API em http://localhost:8006/docs, RabbitMQ, Prometheus, Grafana, Jaeger
```
| Serviço | Endereço |
| --- | --- |
| API (Swagger) | http://localhost:8006/docs |
| RabbitMQ (UI) | http://localhost:15672 |
| Grafana · Prometheus · Jaeger | http://localhost:3000 · http://localhost:9090 · http://localhost:16686 |

Testes e qualidade (dentro desta pasta):
```bash
pip install -r requirements.txt pytest pytest-cov flake8 black
black --check src/ && flake8 src/ --max-line-length=120
PYTHONPATH=. pytest --cov=src --cov-fail-under=75 tests/
```
Token de desenvolvimento para testar a API: `python scripts/gen_token.py <usuario> <cliente|atendente|gestor>`.
Portal em desenvolvimento: `cd frontend && cp .env.example .env.local && npm install && npm run dev`.

## Estrutura do Módulo
- `docs/` — documentação (`01_product_vision.md` a `11_atam.md` no padrão da disciplina; extras a partir de `12_`; ADRs em `adr/`)
- `src/` — código em camadas (`domain/`, `application/`, `infrastructure/`, `api/`)
- `tests/` — `unit/`, `integration/`, `contract/`, `security/`, `load/` (K6) e `e2e/` (Playwright, manual)
- `monitoring/` — Prometheus e dashboards Grafana
- `contracts/` — contratos que **entregamos** (`provided/`, gerado do código) e que **recebemos** dos outros squads (`consumed/`)
- `migrations/` — Alembic · `openapi.yaml` — contrato REST (gerado) · `frontend/` — portal

## Referências Corporativas
- [Catálogo de Eventos](../../corporate/event_catalog.md)
- [Context Map Corporativo](../../corporate/context_map.md)
- [Template de ADR](../../corporate/adr_template.md)
- [Guia de Contribuição](../../CONTRIBUTING.md)

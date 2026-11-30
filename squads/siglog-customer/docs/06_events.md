# 06 — Eventos de Domínio & Integração (`siglog-customer`)

Consulte o catálogo oficial em [`corporate/event_catalog.md`](../../../corporate/event_catalog.md).
Todos os eventos seguem o **envelope corporativo** (`eventType`, `version`, `eventId`, `occurredAt`, `producer`, `payload`), exchange `siglog.events` (topic, durável) e routing key `<modulo>.<evento_snake_case>`.
Os contratos completos (JSON Schema e AsyncAPI) estão em `contracts/provided/` e são **gerados do código** (`scripts/gerar_contratos.py`); um teste automatizado garante que o código só publica eventos válidos.

## Eventos Publicados por `siglog-customer`
| Evento | Routing key | Origem | Consumidores previstos |
| --- | --- | --- | --- |
| `CotacaoSolicitada` | `customer.cotacao_solicitada` | local do squad | `siglog-finance` (opcional) |
| `PedidoCriado` | `customer.pedido_criado` | **oficial** (catálogo corporativo) | `siglog-wms`, `siglog-finance` |
| `ChamadoAberto` | `customer.chamado_aberto` | local do squad | indicadores de SAC |
| `SinistroReclamado` | `customer.sinistro_reclamado` | local do squad | `siglog-finance` (estorno e indenização) |
| `EntregaAvaliada` | `customer.entrega_avaliada` | **oficial** (catálogo corporativo) | `siglog-fleet`, `siglog-people`, `siglog-wms` |
| `ClienteNotificado` | `customer.cliente_notificado` | local do squad | auditoria |

> `SinistroReclamado` é a reclamação feita pelo cliente no portal. O evento oficial `SinistroRegistrado` pertence ao `siglog-track` (ocorrência em trânsito) e não é publicado por este módulo.

## Eventos Consumidos por `siglog-customer`
| Evento (oficial) | Produtor | Uso previsto no portal | Situação |
| --- | --- | --- | --- |
| `CargaRecebidaNoCD` | `siglog-wms` | Mostrar a carga como recebida no CD no pedido | **Pendente** (consumidor não implementado) |
| `ViagemIniciada` | `siglog-fleet` | Atualizar o rastreamento para “em transporte” | **Pendente** |
| `SensorTemperaturaAlerta` | `siglog-track` | Avisar o cliente e abrir chamado automático | **Pendente** |
| `CTeEmitido` | `siglog-finance` | Mostrar documento fiscal e cobrança no pedido | **Pendente** |
| `SinistroRegistrado` | `siglog-track` | Vincular a ocorrência ao pedido e ao SAC | **Pendente** |

Hoje o portal já consulta **por API** (com URL e chave configuráveis na tela Integrações) o WMS, o Financeiro e o Rastreamento; os consumidores de eventos acima dependem do aceite dos contratos pelos outros squads.
Regra de consumo: idempotência por `eventId` (`scripts/consumir_eventos.py` é a referência).

## Exemplos de Payload (Contrato Corporativo)
### `CotacaoSolicitada`
```json
{
  "eventType": "CotacaoSolicitada",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "cotacaoId": "3f6c8f0e-6b1d-4c2a-9a55-1a2b3c4d5e61",
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b",
    "origem": "São Paulo/SP",
    "destino": "Recife/PE",
    "pesoKg": 120.5,
    "volumeM3": 1.2
  }
}
```

### `PedidoCriado`
```json
{
  "eventType": "PedidoCriado",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "pedidoId": "6d2331ec-0a1b-4c2d-8e3f-4a5b6c7d8e9f",
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b",
    "origem": "São Paulo/SP",
    "destino": "Recife/PE",
    "itens": [
      {
        "sku": "CARGA-GERAL",
        "quantidade": 1,
        "pesoKg": 120.5
      }
    ],
    "tipoCarga": "SECA",
    "slaHoras": 72,
    "cotacaoId": "3f6c8f0e-6b1d-4c2a-9a55-1a2b3c4d5e61",
    "volumeM3": 1.2,
    "valorEstimadoBRL": "290.40"
  }
}
```

### `ChamadoAberto`
```json
{
  "eventType": "ChamadoAberto",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "ticketId": "5a4a428f-9b8c-4d7e-a6f5-1e2d3c4b5a69",
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b",
    "pedidoId": "6d2331ec-0a1b-4c2d-8e3f-4a5b6c7d8e9f",
    "categoria": "ATRASO",
    "prioridade": "ALTA"
  }
}
```

### `SinistroReclamado`
```json
{
  "eventType": "SinistroReclamado",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "sinistroId": "7b8c9d0e-1f2a-4b3c-8d4e-5f6a7b8c9d0e",
    "pedidoId": "6d2331ec-0a1b-4c2d-8e3f-4a5b6c7d8e9f",
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b",
    "tipoSinistro": "AVARIA",
    "valorReclamadoBRL": "180.00"
  }
}
```

### `EntregaAvaliada`
```json
{
  "eventType": "EntregaAvaliada",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "avaliacaoId": "1c2d3e4f-5a6b-4c7d-8e9f-0a1b2c3d4e5f",
    "pedidoId": "6d2331ec-0a1b-4c2d-8e3f-4a5b6c7d8e9f",
    "viagemId": null,
    "nota": 5,
    "comentario": "Tudo certo",
    "entregueNoPrazo": null,
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b"
  }
}
```

### `ClienteNotificado`
```json
{
  "eventType": "ClienteNotificado",
  "version": "1.0",
  "eventId": "0b1c2d3e-4f5a-4b6c-8d7e-9f0a1b2c3d4e",
  "occurredAt": "2026-11-27T12:00:00Z",
  "producer": "siglog-customer",
  "payload": {
    "clienteId": "b2852258-1c3d-4e5f-8a9b-0c1d2e3f4a5b",
    "canal": "email",
    "motivo": "pedido EM_TRANSPORTE"
  }
}
```

# CryptoPulse Pipeline

> Pipeline de dados em tempo real para monitoramento de criptomoedas, construído na Google Cloud Platform como projeto de aprendizado de Engenharia de Dados na nuvem.

**Status:** 🚧 Em construção (Fase 1 — Planejamento concluída)

---

## Sobre o projeto

O CryptoPulse Pipeline captura cotações de criptomoedas em tempo real via **Binance WebSocket**, armazena esse histórico na **Google Cloud Platform** e disponibiliza os dados para consultas analíticas em **SQL** e visualização em dashboard.

O objetivo principal do projeto é servir como estudo prático de Engenharia de Dados em Cloud (GCP), utilizando, sempre que possível, os recursos gratuitos (free tier) da plataforma.

## Problema de negócio

Hoje, o acompanhamento de preços de criptoativos costuma ser feito manualmente, através de plataformas de terceiros, sem histórico próprio, sem possibilidade de cruzar dados entre ativos com SQL, e sem monitoramento automatizado de eventos de mercado (picos de volatilidade, por exemplo).

O CryptoPulse resolve isso construindo um histórico próprio de dados de mercado, coletado diretamente da Binance, armazenado de forma estruturada e consultável.

## Objetivo

- Capturar cotações em tempo real de um conjunto de pares de criptomoedas (ex: BTCUSDT, ETHUSDT) via WebSocket da Binance;
- Armazenar esse histórico de forma durável e de baixo custo na GCP;
- Disponibilizar uma camada analítica em BigQuery para consultas SQL;
- Fornecer uma visualização simples de tendências de preço e volume.

### Perguntas de negócio que o pipeline responde

- Qual foi a variação percentual de preço de um ativo em uma janela de tempo (1h, 24h, 7 dias)?
- Qual o volume negociado por hora/dia de cada par monitorado?
- Existem picos de volatilidade (variações anormais em curto intervalo)?
- Como preço e volume se relacionam ao longo do tempo?
- Qual ativo monitorado teve o melhor/pior desempenho em um período?

## Arquitetura

**Binance WebSocket → Consumidor Python → Cloud Storage (raw) → BigQuery (raw + analytics) → Looker Studio / SQL**

```mermaid
flowchart LR
    A[Binance WebSocket<br/>Stream de cotações] -->|JSON via WebSocket| B[Script Python<br/>Cloud Run Job / VM e2-micro]
    B -->|Grava arquivos JSON/JSONL| C[(Cloud Storage<br/>bucket raw)]
    C -->|Load / External Table| D[(BigQuery<br/>dataset raw)]
    D -->|SQL - View/Transformação| E[(BigQuery<br/>dataset analytics)]
    E --> F[Looker Studio<br/>Dashboard gratuito]
    E --> G[Consultas SQL<br/>ad-hoc]
```

Decisões de arquitetura e evolução futura (Pub/Sub, Terraform, detecção de anomalias) estão documentadas em `docs/architecture.md` (a ser criado durante o desenvolvimento).

## Tecnologias utilizadas

| Camada | Tecnologia |
|---|---|
| Ingestão | Python (`websockets`) |
| Execução do consumidor | Cloud Run Job ou Compute Engine (`e2-micro`) — a definir |
| Armazenamento bruto | Google Cloud Storage |
| Camada analítica | Google BigQuery |
| Visualização | Looker Studio |
| Containerização | Docker |
| Versionamento | Git / GitHub |

## Fluxo de dados

1. O consumidor Python conecta-se ao WebSocket da Binance e recebe eventos de ticker em tempo real;
2. Os eventos são armazenados em buffer e periodicamente gravados em arquivos JSONL no Cloud Storage;
3. Os arquivos novos são carregados do Storage para uma tabela `raw` no BigQuery;
4. Uma transformação SQL gera uma tabela/view `analytics`, com tipos corretos, colunas derivadas e particionamento por data;
5. Looker Studio e consultas SQL ad-hoc consomem a camada `analytics`.

## Estrutura do projeto

```
crypto-pulse-pipeline/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── docs/
│   └── architecture.md
├── src/
│   ├── ingestion/
│   │   └── binance_consumer.py
│   ├── storage/
│   │   └── gcs_writer.py
│   ├── transform/
│   │   └── load_to_bigquery.py
│   └── utils/
│       ├── config.py
│       └── logger.py
├── sql/
│   ├── raw/
│   └── analytics/
├── tests/
├── docker/
│   └── Dockerfile
└── infra/
```

## Pré-requisitos

*(a preencher na Fase 2 — Ambiente local)*

## Configuração do ambiente

*(a preencher na Fase 2 — Ambiente local)*

## Configuração da Binance

*(a preencher na Fase 3 — Binance)*

## Configuração da GCP

*(a preencher na Fase 4 — GCP)*

## IAM e permissões

*(a preencher na Fase 4 — GCP)*

## Execução local

*(a preencher na Fase 5 — Ingestão)*

## Deploy

*(a preencher na Fase 10 — Automação)*

## Pipeline

*(a preencher ao longo das Fases 5 a 8)*

## Transformações

*(a preencher na Fase 7 — Processamento)*

## Consultas

*(a preencher na Fase 8 — Camada analítica)*

## Monitoramento

*(a preencher ao longo do projeto)*

## Custos

| Serviço | Free tier | Risco | Mitigação |
|---|---|---|---|
| Cloud Storage | ~5GB/mês grátis (região US) | Baixo | Política de lifecycle para dados antigos |
| BigQuery | 1TB consulta + 10GB armazenamento grátis/mês | Baixo | Particionamento por data, evitar `SELECT *` |
| Cloud Run / Compute Engine | Cloud Run generoso; e2-micro grátis (1 instância, regiões elegíveis) | Médio | Budget alert configurado antes de criar recursos |
| Looker Studio | Gratuito | Nenhum | — |

Um alerta de orçamento (budget alert) será configurado na Fase 4, antes da criação de qualquer recurso pago.

## Limitações

*(a preencher ao longo do projeto)*

## Melhorias futuras

- Substituir gravação em batch por ingestão via Pub/Sub;
- Infraestrutura como código com Terraform;
- Detecção de anomalias (z-score / desvio padrão móvel);
- Modelo preditivo de tendência de curto prazo;
- Alertas automáticos via Cloud Function.

## Conclusão

*(a preencher na Fase 12 — Documentação)*

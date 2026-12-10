# SupportIQ Architecture

SupportIQ is **one AI support engine** that serves many businesses (tenants).
Each tenant gets its own knowledge, tools, rules and conversation history.
The engine itself is the same for all of them.

```
Customer website ──► React chat widget ──► FastAPI gateway
                                            (auth · tenant resolution · rate limits · validation)
                                                    │
                                                    ▼
                                          LangGraph agent engine
                                     (intent · risk · routing · state)
                                    ┌───────────┼───────────┐
                                    ▼           ▼           ▼
                                   RAG        Tools      Human handover
                                (knowledge) (actions)
                                    │           │
                     PostgreSQL + pgvector   Policy engine (deterministic Python)
                                    │
                               LLM provider (xAI Grok, OpenAI-compatible)
```

## Three layers

| Layer | What it is | Changes per tenant? |
|---|---|---|
| A. Universal agent engine | Intent, RAG, tool calling, guardrails, escalation | No |
| B. Tenant configuration | `config/tenants/<tenant>.yaml`: assistant, knowledge, tools, policy numbers | Yes |
| C. Business integrations | Adapters to the tenant's real systems (DB, REST API, CRM) | Yes |

## Golden rule

> **The LLM interprets the request. Backend code decides whether an action is allowed.**

Refund and cancellation eligibility is computed by `supportiq.policies.engine`,
a pure Python module with no LLM inside. The agent may only *propose* an action;
the backend re-checks eligibility inside the transaction before executing it.

## Security rules

- Tenant identity is resolved on the server from the widget key, never from a
  `tenant_id` field in the request body.
- Every tenant-owned database row carries `tenant_id`, and every query filters on it.
- Private order data is only returned after verification (order ID + phone).
- Failed verification returns the same generic message whether the order exists or not,
  so attackers cannot discover valid order IDs.
- LLM API keys live only on the server (`.env`), never in frontend JavaScript.

## Phase status

| Phase | Area | Status |
|---|---|---|
| 0 | Project foundation | ✅ Done |
| 1 | Data layer and business logic | ⏳ Next |
| 2 | RAG knowledge engine | — |
| 3 | LLM (Grok) and tool calling | — |
| 4 | LangGraph agent | — |
| 5 | Multi-tenant backend | — |
| 6 | Frontend and widget | — |
| 7 | Testing and evaluation | — |
| 8 | Deployment | — |

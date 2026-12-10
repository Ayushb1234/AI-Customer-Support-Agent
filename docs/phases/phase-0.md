# Phase 0: Project Foundation (Hinglish explanation)

Is phase mein humne koi AI nahi likha. Humne sirf **mazboot neev** banayi, taaki aage ke saare phases ek hi structure follow karein.

## Kya bana?

| File | Kya karti hai | Kyun zaroori hai |
|---|---|---|
| `pyproject.toml` | Project ki dependencies, pytest aur ruff ka config | Ek command (`pip install -e ".[dev]"`) se poora setup ho jaata hai |
| `backend/src/supportiq/main.py` | FastAPI app banata hai (`create_app()`) | Factory function ki wajah se tests apna fresh app bana sakte hain |
| `core/config.py` | `.env` se settings padhta hai (`SUPPORTIQ_` prefix) | Secrets code mein hardcode nahi hote; Grok ki API key bhi yahin se aayegi |
| `core/security.py` | Phone number normalize aur mask karta hai | `+91 98765-43210` aur `9876543210` dono same maane jaayein |
| `tenants/schemas.py` | Tenant YAML ka Pydantic schema | Har business ki config validate hoti hai, galat config pe app start hi nahi hoga |
| `config/tenants/*.yaml` | Do demo tenants: ShopSmart (e-commerce) aur Northfield University | Ek engine, alag-alag business: yahi multi-tenant ka idea hai |
| `agent/state.py` | LangGraph agent ka typed state | Phase 4 mein graph ke saare nodes isi shape pe kaam karenge |
| `Dockerfile`, `infra/docker-compose.yml` | API + PostgreSQL (pgvector ke saath) | Kisi bhi machine pe same environment |
| `.github/workflows/ci.yml` | Har push pe lint + tests | Toota hua code `main` mein merge nahi hoga |

## Important design decisions

1. **`src/` layout**: package `backend/src/supportiq` mein hai. Isse tests hamesha *installed* package test karte hain, galti se local folder nahi.
2. **`SUPPORTIQ_REFERENCE_DATE`**: refund ka 7-din wala rule "aaj" ki date pe depend karta hai. Evaluation ke time "aaj" fix rakhna padta hai, warna aaj pass hone wala test kal fail ho jaayega.
3. **LLM provider = xAI Grok**: Grok ka API OpenAI-compatible hai, isliye sirf `base_url = https://api.x.ai/v1` aur API key badalni padti hai. Provider config mein hai, code mein nahi, toh baad mein OpenAI/Gemini pe switch karna aasaan rahega.
4. **SQLite default, PostgreSQL production**: Windows pe bina Docker ke bhi project chal jaaye, isliye local default SQLite hai. Docker Compose wala PostgreSQL + pgvector Phase 2 (RAG) mein zaroori ho jaayega.

## Tests

- `test_health.py`: `/health` endpoint `ok` deta hai.
- `test_tenant_config.py`: dono tenant configs load hoti hain, galat tenant_id aur duplicate tools reject hote hain, phone normalize sahi hota hai.

## Interview mein kya bolna hai

> "Maine pehle din se config-driven architecture banaya. Ek naya business add karne ke liye code nahi, sirf ek YAML file likhni padti hai, aur Pydantic usse startup pe validate karta hai."

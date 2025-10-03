## KisanMitra Backend (FastAPI + LiveKit + Cerebras)

### Setup
1. Create a virtualenv and install deps:
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
2. Copy env and edit values:
```bash
cp .env.example .env
```

### Run
```bash
uvicorn app.main:app --reload
```

To run the LiveKit agent worker (console test):
```bash
python test_agent_console.py
```

Or run your own process using `app.agents.worker.worker_options`.

### Endpoints
- `GET /` health
- `GET /api/context` → returns loaded grounding text from `context/`
- `POST /api/context/reload` → force reload context from disk
- `POST /api/sessions` → returns `session_id`
- `GET /api/sessions/{id}` / `DELETE /api/sessions/{id}`
- `POST /api/chat` → farmer advisor chat; optional streaming SSE if `stream=true`
  - Body: `{ session_id, user_input, history?, location?, language? }`
- `POST /api/livekit/token` → create LiveKit access token (requires env vars)
- `WS /ws/voice` → PCM echo MVP (separate from LiveKit)

Notes:
- Sales/tech/pricing agents are removed. The system now exposes a single farmer advisory agent (KisanMitra).
- The LiveKit worker runs a voice agent using Cerebras as the LLM backend.

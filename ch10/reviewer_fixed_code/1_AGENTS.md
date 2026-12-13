AGENTS.md  (written before any feature)
## What this is
A risk-screening service. Diagnosis-stage only. It never recommends treatment.
## Conventions
- Python + FastAPI. Routes stay thin; logic lives in app/services/.
- All config comes from settings. No magic numbers.
- Every endpoint ships with a test in tests/, following the existing pattern.
## Never
- Never put business logic in a route handler.
- Never expose the internal knowledge base in a user-facing response.

# Operations preview

Account mode enforces free-plan UTC daily request limits: 30 chat, 10 assessment, 10 transcription. Requests are counted before execution, including failures. Plus and premium limits are proposals only; no paid entitlement or billing exists. Local mode does not enforce quotas. Pitch and repetition endpoints need separate abuse protection before launch.

Build: docker build -t speaking-loop-api .
Run locally: docker run --rm -p 127.0.0.1:8000:8000 -v speaking-loop-data:/data speaking-loop-api

The container includes the API only, defaults to fixture model and disabled transcription. Ollama networking, optional voice dependencies, frontend container, TLS and production deployment remain unverified. Never publish this preview directly.

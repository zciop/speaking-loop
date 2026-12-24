# P0 foundation
Local-only prototype. The API currently trusts caller-supplied learner IDs and success labels; do not expose publicly until authentication, authorization and assessment validation exist.
Native and target languages are independent. Mandarin script variants share a language family but currently have separate memory keys.
SQLite attempts are append-only evidence; transfer is a heuristic based on distinct successful contexts, not a validated proficiency score.
Provider interface supports local Ollama and deterministic fixture. Fixture is never a real tutor.
Run: pip install -e '.[test]' ; python -m unittest discover -s tests ; uvicorn speaking_loop.api:app --host 127.0.0.1
Next: language-specific content modules, web UI, CI and live provider verification.

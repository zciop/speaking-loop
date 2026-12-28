# Local live mode

On the host install Ollama and run `ollama pull qwen3:4b`. Install Python dependencies with `pip install -e '.[test,voice]'`. Run `python scripts/live_probe.py` from the repository root, optionally with `--audio sample.wav --target ja`. The first Whisper run downloads model weights. No paid API is required, but local compute and downloads are needed.

For Docker Desktop use `docker compose -f compose.yaml -f compose.live.yaml up --build`. Ollama must be reachable from the container; verify host binding and firewall without exposing Ollama to the public internet. The override is opt-in and untested. The probe measures connectivity and latency, not linguistic correctness. No pronunciation score is produced.

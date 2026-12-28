from typing import Protocol
import json
import os
from urllib.request import Request, urlopen

class Provider(Protocol):
    def reply(self, messages: list[dict[str, str]]) -> str: ...

class OllamaProvider:
    def __init__(self, model=None, base_url=None):
        self.model = model or os.getenv('SPEAKING_LOOP_MODEL','qwen3:4b')
        self.base_url = (base_url or os.getenv("SPEAKING_LOOP_OLLAMA_URL","http://127.0.0.1:11434")).rstrip("/")

    def reply(self, messages):
        request = Request(self.base_url + "/api/chat",
            data=json.dumps({"model": self.model, "messages": messages, "stream": False}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urlopen(request, timeout=90) as response:
            return json.load(response)["message"]["content"]

class FixtureProvider:
    """Deterministic test double; not a real tutor."""
    def reply(self, messages):
        return "Fixture response"

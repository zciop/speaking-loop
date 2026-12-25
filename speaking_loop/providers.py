from typing import Protocol
import json
from urllib.request import Request, urlopen

class Provider(Protocol):
    def reply(self, messages: list[dict[str, str]]) -> str: ...

class OllamaProvider:
    def __init__(self, model="qwen3:4b", base_url="http://127.0.0.1:11434"):
        self.model = model
        self.base_url = base_url.rstrip("/")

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

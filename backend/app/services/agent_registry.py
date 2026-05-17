import os
import re
from pathlib import Path

import yaml

from app.agents.schemas import AgentDefinition
from app.core.config import settings


class AgentRegistry:
    def __init__(self, agents: dict[str, AgentDefinition]):
        self._agents = agents

    @classmethod
    def load(cls, registry_path: Path | None = None) -> "AgentRegistry":
        path = registry_path or (settings.agents_dir / "registry.yaml")
        with path.open(encoding="utf-8") as f:
            raw = f.read()

        raw = _substitute_env(raw)
        data = yaml.safe_load(raw)
        agents = {
            item["id"]: AgentDefinition(**item)
            for item in data.get("agents", [])
        }
        return cls(agents)

    def get(self, agent_id: str) -> AgentDefinition | None:
        return self._agents.get(agent_id)

    def list_all(self) -> list[AgentDefinition]:
        return list(self._agents.values())

    def list_enabled(self) -> list[AgentDefinition]:
        return [a for a in self._agents.values() if a.enabled]


def _substitute_env(text: str) -> str:
    def replacer(match: re.Match[str]) -> str:
        key = match.group(1)
        return os.getenv(key, match.group(0))

    return re.sub(r"\$\{(\w+)\}", replacer, text)

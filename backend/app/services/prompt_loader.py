from pathlib import Path

from app.core.config import settings


class PromptLoader:
    def __init__(self, base_dir: Path | None = None):
        self.base_dir = base_dir or settings.prompts_dir

    def load(self, prompt_path: str) -> str:
        """Charge un prompt relatif à la racine du projet (ex: prompts/system/assistant.md)."""
        path = Path(prompt_path)
        if not path.is_absolute():
            # chemins du registry sont relatifs à la racine repo
            path = self.base_dir.parent / prompt_path
            if not path.exists():
                path = self.base_dir / Path(prompt_path).name

        if not path.exists():
            raise FileNotFoundError(f"Prompt introuvable : {prompt_path}")

        return path.read_text(encoding="utf-8")

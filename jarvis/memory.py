import json
from pathlib import Path

class MemoryStore:

    def __init__(self, path=None):
        default_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "memory.json"
        )

        self.path = Path(path) if path else default_path
        self.path.parent.mkdir(parents=True, exist_ok=True)

        if not self.path.exists():
            self.path.write_text("{}", encoding="utf-8")

        self._data = self._load()

    def _load(self):
        try:
            data = json.loads(
                self.path.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Invalid JSON in memory file: {self.path}"
            ) from exc

        if not isinstance(data, dict):
            raise ValueError("Memory file must contain a JSON object.")

        if not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in data.items()
        ):
            raise ValueError("Memory keys and values must be strings.")

        return data

    def _save(self):
        temporary_path = self.path.with_suffix(".json.tmp")

        temporary_path.write_text(
            json.dumps(self._data, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

        temporary_path.replace(self.path)

    def remember(self, key, value):
        key = key.strip().lower()
        value = value.strip()

        if not key:
            raise ValueError("Memory key cannot be empty.")

        if not value:
            raise ValueError("Memory value cannot be empty.")

        self._data[key] = value
        self._save()

    def recall(self, key):
        return self._data.get(key.strip().lower())

    def all(self):
        return self._data.copy()

    def forget(self, key):
        key = key.strip().lower()

        if key not in self._data:
            return False

        del self._data[key]
        self._save()

        return True
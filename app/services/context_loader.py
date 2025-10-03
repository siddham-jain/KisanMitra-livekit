from pathlib import Path
from typing import Dict, Optional
import time


class ContextLoader:
    def __init__(self, context_dir: str = "context") -> None:
        self._context_dir = Path(context_dir)
        self._context_dir.mkdir(exist_ok=True)
        self._cache_text: Optional[str] = None
        self._cache_mtime: float = 0.0

    def _current_mtime(self) -> float:
        latest = 0.0
        for p in self._context_dir.glob("*"):
            if p.is_file():
                latest = max(latest, p.stat().st_mtime)
        return latest

    def load_text(self, force: bool = False) -> str:
        mtime = self._current_mtime()
        if not force and self._cache_text is not None and mtime <= self._cache_mtime:
            return self._cache_text

        chunks = []
        for p in sorted(self._context_dir.glob("*")):
            if not p.is_file():
                continue
            try:
                content = p.read_text(encoding="utf-8")
                chunks.append(f"\n=== {p.name} ===\n{content}\n")
            except Exception:
                continue

        text = ("".join(chunks)).strip() or "No files found"
        self._cache_text = text
        self._cache_mtime = mtime
        return text

    def list_files(self) -> Dict[str, int]:
        files: Dict[str, int] = {}
        for p in self._context_dir.glob("*"):
            if p.is_file():
                try:
                    files[p.name] = len(p.read_text(encoding="utf-8"))
                except Exception:
                    files[p.name] = 0
        return files


context_loader = ContextLoader()

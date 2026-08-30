import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
CACHE_DIR = ROOT / "cache"


def sha256_file(path: str) -> str:
    hasher = hashlib.sha256()

    with open(path, "rb") as f:
        while True:
            chunk = f.read(1024 * 1024)

            if not chunk:
                break

            hasher.update(chunk)

    return hasher.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()


def load_json(path: Path) -> Any | None:
    if not path.exists():
        return None

    try:
        return json.loads(
            path.read_text(encoding="utf-8")
        )
    except Exception:
        return None


def save_json(path: Path, data: Any):
    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    path.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


def get_transcript_cache_path(
    audio_hash: str,
) -> Path:
    return (
        CACHE_DIR
        / "transcripts"
        / f"{audio_hash}.json"
    )


def get_plan_cache_path(
    cache_key: str,
) -> Path:
    return (
        CACHE_DIR
        / "plans"
        / f"{cache_key}.json"
    )
from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent

INPUT_DIR = ROOT / "input"
OUTPUT_DIR = ROOT / "output"

ASSETS_DIR = OUTPUT_DIR / "assets"
SFX_DIR = INPUT_DIR / "sfx"

MANIFEST_PATH = ASSETS_DIR / "manifest.json"


# --------------------------------------------------
# DIRECTORIES
# --------------------------------------------------

def ensure_assets_dir() -> Path:
    ASSETS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )
    return ASSETS_DIR


def ensure_sfx_dir() -> Path:
    SFX_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )
    return SFX_DIR


# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def sha256_text(value: str) -> str:
    return hashlib.sha256(
        str(value).encode("utf-8")
    ).hexdigest()


def slugify(value: str) -> str:
    value = str(value or "").strip().lower()

    value = re.sub(
        r"[^\w\s-]",
        "",
        value,
        flags=re.UNICODE,
    )

    value = re.sub(
        r"[\s_-]+",
        "-",
        value,
    )

    value = value.strip("-")

    return value or "asset"


def safe_filename(value: str) -> str:
    value = str(value or "").strip()

    value = re.sub(
        r'[<>:"/\\|?*]',
        "_",
        value,
    )

    return value.strip() or "asset"


def get_file_hash(path: str | Path) -> str:
    path = Path(path)

    hasher = hashlib.sha256()

    with path.open("rb") as file:
        while True:
            chunk = file.read(1024 * 1024)

            if not chunk:
                break

            hasher.update(chunk)

    return hasher.hexdigest()


# --------------------------------------------------
# ASSET MANIFEST
# --------------------------------------------------

def load_asset_manifest() -> dict[str, Any]:
    ensure_assets_dir()

    if not MANIFEST_PATH.exists():
        return {
            "assets": {},
        }

    try:
        data = json.loads(
            MANIFEST_PATH.read_text(
                encoding="utf-8"
            )
        )

        if not isinstance(data, dict):
            return {
                "assets": {},
            }

        if "assets" not in data:
            data["assets"] = {}

        return data

    except Exception:
        return {
            "assets": {},
        }


def save_asset_manifest(
    manifest: dict[str, Any],
) -> None:
    ensure_assets_dir()

    MANIFEST_PATH.write_text(
        json.dumps(
            manifest,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


def register_asset(
    key: str,
    path: str | Path,
    metadata: dict[str, Any] | None = None,
) -> None:
    manifest = load_asset_manifest()

    manifest["assets"][key] = {
        "path": str(Path(path).resolve()),
        "metadata": metadata or {},
    }

    save_asset_manifest(
        manifest
    )


def get_cached_asset(
    key: str,
) -> str | None:
    manifest = load_asset_manifest()

    item = manifest.get(
        "assets",
        {},
    ).get(key)

    if not item:
        return None

    if isinstance(item, str):
        path = Path(item)
    else:
        path = Path(
            item.get("path", "")
        )

    if path.exists():
        return str(path.resolve())

    return None


# --------------------------------------------------
# SFX INDEX
# --------------------------------------------------

def build_sfx_index(
    sfx_dir: str | Path | None = None,
) -> dict[str, Any]:
    """
    تمام فایل‌های صوتی داخل input/sfx را index می‌کند.

    Agent از این index برای پیدا کردن صداهای:
    whoosh / click / pop / blip / impact / transition
    استفاده می‌کند.
    """

    if sfx_dir is None:
        folder = ensure_sfx_dir()
    else:
        folder = Path(sfx_dir)

    result: dict[str, Any] = {
        "root": str(folder.resolve()),
        "count": 0,
        "files": [],
        "by_name": {},
        "by_tag": {},
    }

    if not folder.exists():
        return result

    supported_extensions = {
        ".mp3",
        ".wav",
        ".ogg",
        ".m4a",
        ".aac",
    }

    for file in sorted(
        folder.rglob("*")
    ):
        if not file.is_file():
            continue

        if (
            file.suffix.lower()
            not in supported_extensions
        ):
            continue

        name = file.stem
        relative = file.relative_to(folder)

        lower_name = name.lower()

        tags = []

        tag_keywords = {
            "whoosh": [
                "whoosh",
                "swish",
                "swoosh",
                "transition",
            ],
            "click": [
                "click",
                "tap",
                "button",
                "ui-click",
            ],
            "pop": [
                "pop",
                "bubble",
            ],
            "blip": [
                "blip",
                "bleep",
                "beep",
                "digital",
                "data",
            ],
            "impact": [
                "impact",
                "hit",
                "slam",
                "boom",
            ],
            "notification": [
                "notification",
                "notify",
                "message",
                "alert",
            ],
            "typing": [
                "typing",
                "keyboard",
                "typewriter",
            ],
            "success": [
                "success",
                "confirm",
                "complete",
                "done",
            ],
        }

        for tag, keywords in tag_keywords.items():
            if any(
                keyword in lower_name
                for keyword in keywords
            ):
                tags.append(tag)

        item = {
            "id": sha256_text(
                str(file.resolve())
            )[:16],
            "name": name,
            "filename": file.name,
            "relative_path": str(relative).replace(
                "\\",
                "/",
            ),
            "path": str(file.resolve()),
            "extension": file.suffix.lower(),
            "tags": tags,
            "hash": get_file_hash(file),
        }

        result["files"].append(
            item
        )

        result["by_name"][
            lower_name
        ] = item

        for tag in tags:
            result["by_tag"].setdefault(
                tag,
                [],
            ).append(item)

    result["count"] = len(
        result["files"]
    )

    return result


def save_sfx_index(
    index: dict[str, Any],
    output_path: str | Path | None = None,
) -> str:
    if output_path is None:
        ensure_assets_dir()

        output_path = (
            ASSETS_DIR
            / "sfx-index.json"
        )

    output_path = Path(
        output_path
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path.write_text(
        json.dumps(
            index,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    return str(
        output_path.resolve()
    )


# --------------------------------------------------
# COPY SFX / ASSETS TO REMOTION
# --------------------------------------------------

def copy_sfx_to_remotion(
    remotion_generated_dir: str | Path,
    sfx_dir: str | Path | None = None,
) -> list[str]:
    """
    SFXها را به:

    remotion-composer/public/generated/sfx

    کپی می‌کند.
    """

    destination_root = Path(
        remotion_generated_dir
    )

    destination = (
        destination_root
        / "sfx"
    )

    destination.mkdir(
        parents=True,
        exist_ok=True,
    )

    source = (
        Path(sfx_dir)
        if sfx_dir is not None
        else ensure_sfx_dir()
    )

    copied: list[str] = []

    if not source.exists():
        return copied

    supported_extensions = {
        ".mp3",
        ".wav",
        ".ogg",
        ".m4a",
        ".aac",
    }

    for file in source.rglob("*"):
        if not file.is_file():
            continue

        if (
            file.suffix.lower()
            not in supported_extensions
        ):
            continue

        relative = file.relative_to(
            source
        )

        target = destination / relative

        target.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        shutil.copy2(
            file,
            target,
        )

        copied.append(
            str(target.resolve())
        )

    return copied


def copy_assets_to_remotion(
    remotion_generated_dir: str | Path,
) -> list[str]:
    """
    Assetهای پردازش‌شده را به:

    remotion-composer/public/generated/assets

    کپی می‌کند.
    """

    source = ensure_assets_dir()

    destination_root = Path(
        remotion_generated_dir
    )

    destination = (
        destination_root
        / "assets"
    )

    destination.mkdir(
        parents=True,
        exist_ok=True,
    )

    copied: list[str] = []

    for file in source.rglob("*"):
        if not file.is_file():
            continue

        if file.name == "manifest.json":
            continue

        if file.name == "sfx-index.json":
            continue

        relative = file.relative_to(
            source
        )

        target = destination / relative

        target.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        shutil.copy2(
            file,
            target,
        )

        copied.append(
            str(target.resolve())
        )

    return copied


# --------------------------------------------------
# COMPATIBILITY HELPERS
# --------------------------------------------------

def normalize_asset_path(
    path: str | Path,
    public_prefix: str = "generated/assets",
) -> str:
    filename = Path(path).name

    return (
        f"{public_prefix}/{filename}"
    )


def prepare_assets(
    assets=None,
    remotion_generated_dir=None,
):
    """
    فعلاً compatibility layer برای agent.py.
    """

    ensure_assets_dir()

    copied = []

    if remotion_generated_dir:
        copied = copy_assets_to_remotion(
            remotion_generated_dir
        )

    return copied


def download_asset(*args, **kwargs):
    return None


def fetch_asset(*args, **kwargs):
    return None


def download_image(*args, **kwargs):
    return None


def clear_asset_cache():
    if ASSETS_DIR.exists():
        for item in ASSETS_DIR.iterdir():
            if item.is_file():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)

    ensure_assets_dir()
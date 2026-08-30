from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI


# ============================================================
# CONFIG
# ============================================================

ROOT = Path(__file__).resolve().parent

INPUT_DIR = ROOT / "input"
OUTPUT_DIR = ROOT / "output"

TRANSCRIPT_CACHE_DIR = OUTPUT_DIR

SUPPORTED_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".mp4",
    ".mpeg",
    ".mpga",
    ".webm",
    ".ogg",
    ".aac",
}


DEFAULT_MODEL = os.getenv(
    "OPENAI_TRANSCRIBE_MODEL",
    "gpt-4o-transcribe",
)


# ============================================================
# ENV / CLIENT
# ============================================================

load_dotenv(
    ROOT / ".env"
)

API_KEY = os.getenv(
    "OPENAI_API_KEY"
)

if not API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY is missing. "
        "Put it in C:\\OpenMontage\\video-agent\\.env"
    )


client = OpenAI(
    api_key=API_KEY
)


# ============================================================
# HELPERS
# ============================================================

def get_audio_fingerprint(
    audio_path: str | Path,
) -> str:
    """
    Fingerprint based on the actual audio file.

    If the audio doesn't change, the same fingerprint
    is generated and the transcription can be reused.
    """

    import hashlib

    path = Path(audio_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {path}"
        )

    sha = hashlib.sha256()

    with path.open("rb") as file:
        while True:
            chunk = file.read(
                1024 * 1024
            )

            if not chunk:
                break

            sha.update(chunk)

    return sha.hexdigest()


def get_cache_path(
    audio_path: str | Path,
) -> Path:

    fingerprint = get_audio_fingerprint(
        audio_path
    )

    return (
        TRANSCRIPT_CACHE_DIR
        / f"transcript-{fingerprint}.json"
    )


def validate_audio_path(
    audio_path: str | Path,
) -> Path:

    path = Path(audio_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Audio path is not a file: {path}"
        )

    if (
        path.suffix.lower()
        not in SUPPORTED_EXTENSIONS
    ):
        raise ValueError(
            "Unsupported audio format: "
            f"{path.suffix}\n"
            f"Supported formats: "
            f"{', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    return path


# ============================================================
# CACHE
# ============================================================

def load_cached_transcription(
    audio_path: str | Path,
) -> dict[str, Any] | None:

    path = validate_audio_path(
        audio_path
    )

    cache_path = get_cache_path(
        path
    )

    if not cache_path.exists():
        return None

    try:
        data = json.loads(
            cache_path.read_text(
                encoding="utf-8"
            )
        )

        if not isinstance(
            data,
            dict,
        ):
            return None

        text = data.get(
            "text",
            "",
        )

        if not isinstance(
            text,
            str,
        ):
            return None

        if not text.strip():
            return None

        return data

    except Exception:
        return None


def save_transcription(
    transcription: dict[str, Any] | str,
    output_path: str | Path,
) -> str:

    output_path = Path(
        output_path
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if isinstance(
        transcription,
        str,
    ):
        data = {
            "text": transcription,
            "language": "fa",
        }
    else:
        data = dict(
            transcription
        )

    output_path.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    return str(
        output_path
    )


def save_transcript_txt(
    transcription: dict[str, Any] | str,
    output_path: str | Path,
) -> str:

    output_path = Path(
        output_path
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if isinstance(
        transcription,
        dict,
    ):
        text = transcription.get(
            "text",
            "",
        )
    else:
        text = str(
            transcription
        )

    output_path.write_text(
        text,
        encoding="utf-8",
    )

    return str(
        output_path
    )


# ============================================================
# TRANSCRIPTION API
# ============================================================

def transcribe_audio(
    audio_path: str,
    force: bool = False,
    model: str | None = None,
    max_retries: int = 3,
) -> dict[str, Any]:

    path = validate_audio_path(
        audio_path
    )

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # --------------------------------------------------------
    # CACHE
    # --------------------------------------------------------

    if not force:

        cached = load_cached_transcription(
            path
        )

        if cached:

            print(
                "Using cached transcription."
            )

            return cached

    # --------------------------------------------------------
    # INFO
    # --------------------------------------------------------

    print()
    print("=" * 60)
    print("TRANSCRIPTION")
    print("=" * 60)
    print()

    print(
        f"Audio: {path}"
    )

    print(
        f"Size: {path.stat().st_size / (1024 * 1024):.2f} MB"
    )

    print()

    selected_model = (
        model
        or DEFAULT_MODEL
    )

    last_error = None

    # --------------------------------------------------------
    # API CALL
    # --------------------------------------------------------

    for attempt in range(
        1,
        max_retries + 1,
    ):

        try:

            print(
                f"Attempt {attempt}/{max_retries}..."
            )

            print(
                "Uploading audio..."
            )

            with path.open(
                "rb"
            ) as audio_file:

                # IMPORTANT:
                #
                # Do NOT use verbose_json here.
                #
                # Some current transcription models reject
                # verbose_json and only accept json/text.
                #
                response = (
                    client.audio.transcriptions.create(
                        model=selected_model,
                        file=audio_file,
                        response_format="json",
                        prompt=(
                            "The audio is in Persian (Farsi). "
                            "Transcribe accurately. "
                            "Preserve technical terms and English "
                            "product names such as GPT, Claude, "
                            "Gemini, AI, API, model, agent, "
                            "browser, terminal and coding agent. "
                            "Do not replace Persian words with "
                            "phonetic misspellings when the intended "
                            "technical term is clear."
                        ),
                    )
                )

            # ------------------------------------------------
            # RESPONSE NORMALIZATION
            # ------------------------------------------------

            if hasattr(
                response,
                "model_dump",
            ):
                data = response.model_dump()

            elif isinstance(
                response,
                dict,
            ):
                data = dict(
                    response
                )

            else:
                data = {
                    "text": getattr(
                        response,
                        "text",
                        "",
                    )
                }

            text = str(
                data.get(
                    "text",
                    ""
                )
                or ""
            ).strip()

            if not text:
                raise RuntimeError(
                    "Transcription API returned empty text."
                )

            language = data.get(
                "language",
                "fa",
            )

            result = {
                "text": text,
                "language": language or "fa",
                "model": selected_model,
                "audio": str(
                    path.resolve()
                ),
                "fingerprint": get_audio_fingerprint(
                    path
                ),
            }

            # ------------------------------------------------
            # CACHE
            # ------------------------------------------------

            cache_path = get_cache_path(
                path
            )

            save_transcription(
                result,
                cache_path,
            )

            print(
                "Transcription completed."
            )

            print(
                f"Characters: {len(text)}"
            )

            print(
                f"Cache saved: {cache_path}"
            )

            return result

        except Exception as error:

            last_error = error

            print(
                f"Attempt {attempt} failed:"
            )

            print(
                str(error)
            )

            if attempt < max_retries:

                print(
                    "Retrying in 3 seconds..."
                )

                time.sleep(3)

    raise RuntimeError(
        "Transcription failed after "
        f"{max_retries} attempts: "
        f"{last_error}"
    )


# ============================================================
# SIMPLE TEXT API
# ============================================================

def transcribe_text(
    audio_path: str,
    force: bool = False,
) -> str:

    result = transcribe_audio(
        audio_path,
        force=force,
    )

    return result.get(
        "text",
        "",
    )


# ============================================================
# CACHE STATUS
# ============================================================

def transcription_cache_exists(
    audio_path: str | Path,
) -> bool:

    try:
        path = validate_audio_path(
            audio_path
        )

        cached = load_cached_transcription(
            path
        )

        return cached is not None

    except Exception:
        return False


def get_cached_transcription_path(
    audio_path: str | Path,
) -> Path:

    return get_cache_path(
        validate_audio_path(
            audio_path
        )
    )


# ============================================================
# CLI TEST
# ============================================================

if __name__ == "__main__":

    import sys

    if len(sys.argv) < 2:

        print(
            "Usage:"
        )

        print(
            "python transcribe.py input/E3.mp3"
        )

        raise SystemExit(
            1
        )

    audio = sys.argv[1]

    result = transcribe_audio(
        audio
    )

    print()
    print("=" * 60)
    print("RESULT")
    print("=" * 60)
    print()

    print(
        json.dumps(
            result,
            ensure_ascii=False,
            indent=2,
        )
    )
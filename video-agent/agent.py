import argparse
import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from assets import (
    build_sfx_index,
    prepare_assets,
    save_sfx_index,
)

from config import (
    INPUT_DIR,
    OUTPUT_DIR,
    PLAN_CACHE_DIR,
    REMOTION_GENERATED,
    REMOTION_SFX,
    STYLE_VERSION,
    TRANSCRIPT_CACHE_DIR,
    ensure_directories,
)

from planner import (
    create_plan,
    save_plan,
)

from transcribe import (
    SUPPORTED_EXTENSIONS,
    transcribe_audio,
)

from reference_style import (
    reference_dna_hash,
)


# ============================================================
# PATHS
# ============================================================

PROJECT_DIR = Path(
    __file__
).resolve().parent


# ============================================================
# HASHING
# ============================================================

def sha256_file(
    path: Path,
) -> str:

    digest = hashlib.sha256()

    with path.open(
        "rb"
    ) as file:

        while True:

            chunk = file.read(
                1024 * 1024
            )

            if not chunk:
                break

            digest.update(
                chunk
            )

    return digest.hexdigest()


def sha256_text(
    value: str,
) -> str:

    return hashlib.sha256(
        value.encode(
            "utf-8"
        )
    ).hexdigest()


# ============================================================
# INPUT FILES
# ============================================================

def find_audio() -> Path:

    files = [
        path
        for path in INPUT_DIR.iterdir()
        if (
            path.is_file()
            and path.suffix.lower()
            in SUPPORTED_EXTENSIONS
        )
    ]

    if not files:

        raise FileNotFoundError(
            "No supported audio file found in "
            f"{INPUT_DIR}"
        )

    files.sort(
        key=lambda item: (
            item.stat().st_mtime
        ),
        reverse=True,
    )

    return files[0]


def read_optional_text(
    filename: str,
) -> str:

    path = (
        INPUT_DIR
        / filename
    )

    if not path.exists():
        return ""

    return path.read_text(
        encoding="utf-8"
    ).strip()


# ============================================================
# AUDIO DURATION
# ============================================================

def get_audio_duration(
    path: Path,
) -> float:

    try:

        from mutagen import File

        audio = File(path)

        if (
            audio
            and audio.info
            and audio.info.length
        ):

            return float(
                audio.info.length
            )

    except Exception:
        pass

    try:

        result = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        value = (
            result.stdout
            .strip()
        )

        if value:
            return float(
                value
            )

    except Exception:
        pass

    raise RuntimeError(
        "Could not determine audio duration. "
        "Install mutagen or FFmpeg."
    )


# ============================================================
# TRANSCRIPTION CACHE
# ============================================================

def transcript_cache_path(
    audio_hash: str,
) -> Path:

    return (
        TRANSCRIPT_CACHE_DIR
        / f"{audio_hash}.json"
    )


def load_transcript_cache(
    audio_hash: str,
) -> dict[str, Any] | None:

    path = transcript_cache_path(
        audio_hash
    )

    if not path.exists():
        return None

    try:

        data = json.loads(
            path.read_text(
                encoding="utf-8"
            )
        )

    except Exception as error:

        print(
            "Transcript cache invalid: "
            f"{error}"
        )

        return None

    if not isinstance(
        data,
        dict,
    ):
        return None

    if data.get(
        "audio_hash"
    ) != audio_hash:

        return None

    if not data.get(
        "text"
    ):

        return None

    return data


def save_transcript_cache(
    audio_hash: str,
    transcription: dict[str, Any],
) -> Path:

    path = transcript_cache_path(
        audio_hash
    )

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    data = {
        "audio_hash": audio_hash,
        "text": transcription.get(
            "text",
            "",
        ),
        "language": transcription.get(
            "language",
            "fa",
        ),
        "model": transcription.get(
            "model",
            "",
        ),
    }

    path.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(
        f"Transcription cache saved: "
        f"{path}"
    )

    return path


def save_output_transcript(
    transcription: dict[str, Any],
) -> tuple[Path, Path]:

    transcript_json = (
        OUTPUT_DIR
        / "transcript.json"
    )

    transcript_txt = (
        OUTPUT_DIR
        / "transcript.txt"
    )

    transcript_json.write_text(
        json.dumps(
            transcription,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    transcript_txt.write_text(
        transcription.get(
            "text",
            "",
        ),
        encoding="utf-8",
    )

    return (
        transcript_json,
        transcript_txt,
    )


# ============================================================
# PLAN CACHE
# ============================================================

def plan_fingerprint(
    transcript: str,
    script: str,
    brief: str,
    feedback: str,
    duration: float,
) -> str:

    reference_hash = (
        reference_dna_hash()
    )

    payload = {
        "transcript": transcript,
        "script": script,
        "brief": brief,
        "feedback": feedback,
        "duration": round(
            duration,
            3,
        ),
        "style_version": STYLE_VERSION,
        "planner_model": os.getenv(
            "PLANNER_MODEL",
            "gpt-5-mini",
        ),
        "reference_dna_hash": (
            reference_hash
        ),
        "reference_dna_version": "1.0",
    }

    raw = json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
    )

    return sha256_text(
        raw
    )


def plan_cache_path(
    fingerprint: str,
) -> Path:

    return (
        PLAN_CACHE_DIR
        / f"{fingerprint}.json"
    )


def load_plan_cache(
    fingerprint: str,
) -> dict[str, Any] | None:

    path = plan_cache_path(
        fingerprint
    )

    if not path.exists():
        return None

    try:

        data = json.loads(
            path.read_text(
                encoding="utf-8"
            )
        )

    except Exception as error:

        print(
            f"Plan cache invalid: {error}"
        )

        return None

    if not isinstance(
        data,
        dict,
    ):
        return None

    scenes = data.get(
        "scenes"
    )

    if not isinstance(
        scenes,
        list,
    ):
        return None

    if len(scenes) == 0:
        return None

    return data


def save_plan_cache(
    fingerprint: str,
    plan: dict[str, Any],
) -> Path:

    if not isinstance(
        plan,
        dict,
    ):

        raise TypeError(
            "save_plan_cache expected "
            "a dictionary."
        )

    path = plan_cache_path(
        fingerprint
    )

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    path.write_text(
        json.dumps(
            plan,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(
        f"Plan cache saved: {path}"
    )

    return path


# ============================================================
# PLAN NORMALIZATION
# ============================================================

def normalize_plan_object(
    value: Any,
    *,
    fallback_plan: dict[str, Any] | None = None,
    duration: float | None = None,
    language: str = "fa",
) -> dict[str, Any]:

    fallback = (
        fallback_plan
        if isinstance(
            fallback_plan,
            dict,
        )
        else {}
    )

    # --------------------------------------------------------
    # Dictionary
    # --------------------------------------------------------

    if isinstance(
        value,
        dict,
    ):

        result = dict(
            value
        )

        # Nested plan
        nested_plan = result.get(
            "plan"
        )

        if isinstance(
            nested_plan,
            dict,
        ):

            merged = dict(
                fallback
            )

            merged.update(
                nested_plan
            )

            for key, item in result.items():

                if key != "plan":
                    merged[key] = item

            result = merged

        # Alternate scene key
        if (
            "scenes" not in result
            and isinstance(
                result.get(
                    "items"
                ),
                list,
            )
        ):

            result["scenes"] = (
                result["items"]
            )

        scenes = result.get(
            "scenes"
        )

        if scenes is None:
            scenes = []

        if not isinstance(
            scenes,
            list,
        ):

            raise TypeError(
                "Plan contains invalid scenes."
            )

        result["scenes"] = scenes

        if not result.get(
            "title"
        ):

            result["title"] = (
                fallback.get(
                    "title"
                )
                or "AI Generated Video"
            )

        if not result.get(
            "language"
        ):

            result["language"] = (
                fallback.get(
                    "language"
                )
                or language
            )

        style = result.get(
            "style"
        )

        if not isinstance(
            style,
            dict,
        ):

            style = fallback.get(
                "style"
            )

        if not isinstance(
            style,
            dict,
        ):

            style = {
                "theme": (
                    "premium_motion_explainer"
                ),
                "background": (
                    "very_dark"
                ),
                "primary_accent": (
                    "cyan"
                ),
                "secondary_accent": (
                    "orange"
                ),
            }

        result["style"] = style

        if not isinstance(
            result.get(
                "assets"
            ),
            list,
        ):

            result["assets"] = []

        if duration is not None:

            result["duration"] = float(
                duration
            )

        else:

            try:
                result["duration"] = float(
                    result.get(
                        "duration",
                        0,
                    )
                    or 0
                )
            except Exception:
                result["duration"] = 0.0

        return result

    # --------------------------------------------------------
    # Raw list = scenes
    # --------------------------------------------------------

    if isinstance(
        value,
        list,
    ):

        result = dict(
            fallback
        )

        result["title"] = (
            result.get(
                "title"
            )
            or "AI Generated Video"
        )

        result["language"] = (
            result.get(
                "language"
            )
            or language
        )

        result["duration"] = (
            float(
                duration
            )
            if duration is not None
            else float(
                result.get(
                    "duration",
                    0,
                )
                or 0
            )
        )

        result["style"] = (
            result.get(
                "style"
            )
            or {
                "theme": (
                    "premium_motion_explainer"
                ),
                "background": (
                    "very_dark"
                ),
                "primary_accent": (
                    "cyan"
                ),
                "secondary_accent": (
                    "orange"
                ),
            }
        )

        result["assets"] = (
            result.get(
                "assets",
                [],
            )
            if isinstance(
                result.get(
                    "assets",
                    [],
                ),
                list,
            )
            else []
        )

        result["scenes"] = (
            value
        )

        return result

    # --------------------------------------------------------
    # Pydantic v2
    # --------------------------------------------------------

    if hasattr(
        value,
        "model_dump",
    ):

        try:

            dumped = value.model_dump(
                mode="json"
            )

            return normalize_plan_object(
                dumped,
                fallback_plan=fallback,
                duration=duration,
                language=language,
            )

        except Exception:
            pass

    # --------------------------------------------------------
    # Pydantic v1
    # --------------------------------------------------------

    if hasattr(
        value,
        "dict",
    ):

        try:

            dumped = value.dict()

            return normalize_plan_object(
                dumped,
                fallback_plan=fallback,
                duration=duration,
                language=language,
            )

        except Exception:
            pass

    raise TypeError(
        "Planner/assets returned unsupported type: "
        f"{type(value).__name__}"
    )


# ============================================================
# VOICE
# ============================================================

def copy_voice_to_remotion(
    source: Path,
) -> Path:

    REMOTION_GENERATED.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination = (
        REMOTION_GENERATED
        / "voice.mp3"
    )

    # --------------------------------------------------------
    # If identical file already exists, do nothing.
    # --------------------------------------------------------

    if destination.exists():

        try:

            if (
                sha256_file(
                    source
                )
                ==
                sha256_file(
                    destination
                )
            ):

                print(
                    "Voice already exists in Remotion; "
                    "skipping copy."
                )

                return destination

        except Exception:
            pass

    # --------------------------------------------------------
    # Input is MP3
    # --------------------------------------------------------

    if source.suffix.lower() == ".mp3":

        shutil.copy2(
            source,
            destination,
        )

        return destination

    # --------------------------------------------------------
    # Convert other formats.
    # --------------------------------------------------------

    try:

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(source),
                "-vn",
                "-codec:a",
                "libmp3lame",
                "-b:a",
                "192k",
                str(destination),
            ],
            check=True,
            capture_output=True,
            text=True,
        )

    except Exception as error:

        raise RuntimeError(
            "Could not convert source voice to MP3: "
            f"{error}"
        ) from error

    return destination


# ============================================================
# PLAN -> REMOTION
# ============================================================

def copy_plan_to_remotion(
    plan: dict[str, Any],
) -> Path:

    destination = (
        REMOTION_GENERATED
        / "video-plan.json"
    )

    normalized = normalize_plan_object(
        plan
    )

    save_plan(
        normalized,
        str(destination),
    )

    print(
        f"Plan copied: {destination}"
    )

    return destination


# ============================================================
# MAIN
# ============================================================

def main():

    load_dotenv()

    ensure_directories()

    # --------------------------------------------------------
    # OpenAI key
    # --------------------------------------------------------

    if not os.getenv(
        "OPENAI_API_KEY"
    ):

        raise RuntimeError(
            "OPENAI_API_KEY is missing "
            "in video-agent/.env"
        )

    # --------------------------------------------------------
    # Arguments
    # --------------------------------------------------------

    parser = argparse.ArgumentParser(
        description=(
            "OpenMontage Video Agent"
        )
    )

    parser.add_argument(
        "--audio",
        type=str,
        default=None,
        help="Audio input path.",
    )

    parser.add_argument(
        "--force-transcript",
        action="store_true",
        help=(
            "Regenerate transcription."
        ),
    )

    parser.add_argument(
        "--force-plan",
        action="store_true",
        help=(
            "Regenerate plan only. "
            "Uses cached transcription."
        ),
    )

    parser.add_argument(
        "--force-all",
        action="store_true",
        help=(
            "Regenerate transcription and plan."
        ),
    )

    args = parser.parse_args()

    # --------------------------------------------------------
    # Find audio
    # --------------------------------------------------------

    if args.audio:

        audio_path = Path(
            args.audio
        )

        if not audio_path.is_absolute():

            audio_path = (
                Path.cwd()
                / audio_path
            )

        audio_path = (
            audio_path.resolve()
        )

    else:

        audio_path = find_audio()

    if not audio_path.exists():

        raise FileNotFoundError(
            f"Audio not found: "
            f"{audio_path}"
        )

    # --------------------------------------------------------
    # Text inputs
    # --------------------------------------------------------

    brief = read_optional_text(
        "brief.txt"
    )

    feedback = read_optional_text(
        "feedback.txt"
    )

    script = read_optional_text(
        "script.txt"
    )

    # --------------------------------------------------------
    # Header
    # --------------------------------------------------------

    print()
    print("=" * 60)
    print(
        "OPENMONTAGE VIDEO AGENT"
    )
    print("=" * 60)
    print()

    print(
        f"Input audio: "
        f"{audio_path.name}"
    )

    print(
        f"Brief: "
        f"{'Found' if brief else 'Not found'}"
    )

    print(
        f"Feedback: "
        f"{'Found' if feedback else 'Not found'}"
    )

    print(
        f"Script: "
        f"{'Found' if script else 'Not found'}"
    )

    # --------------------------------------------------------
    # Audio fingerprint
    # --------------------------------------------------------

    audio_hash = sha256_file(
        audio_path
    )

    print()

    print(
        "Audio fingerprint: "
        f"{audio_hash[:16]}..."
    )

    # --------------------------------------------------------
    # Reference DNA
    # --------------------------------------------------------

    reference_hash = (
        reference_dna_hash()
    )

    if (
        reference_hash
        == "NO_REFERENCE_DNA"
    ):

        print(
            "Reference DNA: Not found"
        )

    else:

        print(
            "Reference DNA: "
            f"{reference_hash[:16]}..."
        )

    # ========================================================
    # FORCE FLAGS
    # ========================================================

    force_transcript = (
        args.force_transcript
        or args.force_all
    )

    force_plan = (
        args.force_plan
        or args.force_all
    )

    # ========================================================
    # STEP 1 — TRANSCRIPTION
    # ========================================================

    print()

    print(
        "[1/4] Checking transcription cache..."
    )

    transcription = None

    if not force_transcript:

        transcription = (
            load_transcript_cache(
                audio_hash
            )
        )

    if transcription:

        print(
            "Using cached transcription."
        )

    else:

        print(
            "No valid transcription cache found."
        )

        print(
            "Calling transcription API..."
        )

        transcription = transcribe_audio(
            str(audio_path)
        )

        if not isinstance(
            transcription,
            dict,
        ):

            raise TypeError(
                "transcribe_audio() must "
                "return a dictionary."
            )

        transcript_text = (
            transcription.get(
                "text",
                "",
            )
        )

        if not isinstance(
            transcript_text,
            str,
        ):

            raise TypeError(
                "Transcription text must "
                "be a string."
            )

        if not transcript_text.strip():

            raise RuntimeError(
                "Transcription returned empty text."
            )

        save_transcript_cache(
            audio_hash,
            transcription,
        )

        print(
            "New transcription cached."
        )

    # --------------------------------------------------------
    # Transcript data
    # --------------------------------------------------------

    transcript = (
        transcription.get(
            "text",
            "",
        )
    )

    language = (
        transcription.get(
            "language",
            "fa",
        )
    )

    if not transcript.strip():

        raise RuntimeError(
            "Transcript is empty."
        )

    (
        transcript_json,
        transcript_txt,
    ) = save_output_transcript(
        transcription
    )

    print()

    print(
        f"Language: {language}"
    )

    print(
        "Transcript length: "
        f"{len(transcript)} characters"
    )

    # --------------------------------------------------------
    # Duration
    # --------------------------------------------------------

    duration = get_audio_duration(
        audio_path
    )

    print(
        f"Audio duration: "
        f"{duration:.2f}s"
    )

    # ========================================================
    # STEP 2 — PLAN
    # ========================================================

    print()

    print(
        "[2/4] Checking video plan cache..."
    )

    fingerprint = plan_fingerprint(
        transcript=transcript,
        script=script,
        brief=brief,
        feedback=feedback,
        duration=duration,
    )

    plan = None

    if force_plan:

        print(
            "Plan regeneration forced."
        )

    else:

        plan = load_plan_cache(
            fingerprint
        )

    if plan:

        print(
            "Using cached video plan."
        )

    else:

        print(
            "No valid video plan cache found."
        )

        print(
            "Creating AI video plan..."
        )

        raw_plan = create_plan(
            transcript=transcript,
            duration=duration,
            brief=brief,
            feedback=feedback,
            language=language,
            script=script,
        )

        plan = normalize_plan_object(
            raw_plan,
            duration=duration,
            language=language,
        )

        scenes = plan.get(
            "scenes",
            [],
        )

        if not isinstance(
            scenes,
            list,
        ) or not scenes:

            raise RuntimeError(
                "Planner generated no scenes."
            )

        print(
            f"Planner generated "
            f"{len(scenes)} scenes."
        )

        save_plan_cache(
            fingerprint,
            plan,
        )

    # ========================================================
    # STEP 3 — ASSETS
    # ========================================================

    output_plan = (
        OUTPUT_DIR
        / "video-plan.json"
    )

    # Save canonical planner result first.
    plan = normalize_plan_object(
        plan,
        duration=duration,
        language=language,
    )

    save_plan(
        plan,
        str(output_plan),
    )

    print(
        f"Storyboard saved: "
        f"{output_plan}"
    )

    print()

    print(
        "[3/4] Preparing visual assets..."
    )

    prepared_plan = prepare_assets(
        plan
    )

    plan = normalize_plan_object(
        prepared_plan,
        fallback_plan=plan,
        duration=duration,
        language=language,
    )

    save_plan(
        plan,
        str(output_plan),
    )

    print(
        f"Final storyboard saved: "
        f"{output_plan}"
    )

    # ========================================================
    # STEP 4 — REMOTION
    # ========================================================

    print()

    print(
        "[4/4] Copying files to Remotion..."
    )

    remotion_plan = (
        copy_plan_to_remotion(
            plan
        )
    )

    remotion_voice = (
        copy_voice_to_remotion(
            audio_path
        )
    )

    print(
        f"Voice ready: "
        f"{remotion_voice}"
    )

    # --------------------------------------------------------
    # SFX index
    # --------------------------------------------------------

    sfx_index = build_sfx_index(
        REMOTION_SFX
    )

    sfx_index_path = (
        REMOTION_GENERATED
        / "sfx-index.json"
    )

    save_sfx_index(
        sfx_index,
        sfx_index_path,
    )

    # ========================================================
    # FINAL
    # ========================================================

    print()

    print("=" * 60)

    print(
        "DONE"
    )

    print("=" * 60)

    print()

    final_title = "AI Generated Video"

    final_duration = duration

    final_scene_count = 0

    try:

        saved_plan = json.loads(
            output_plan.read_text(
                encoding="utf-8"
            )
        )

        if isinstance(
            saved_plan,
            dict,
        ):

            final_title = (
                saved_plan.get(
                    "title",
                    final_title,
                )
            )

            saved_duration = (
                saved_plan.get(
                    "duration"
                )
            )

            if isinstance(
                saved_duration,
                (int, float),
            ):

                final_duration = float(
                    saved_duration
                )

            saved_scenes = (
                saved_plan.get(
                    "scenes",
                    [],
                )
            )

            if isinstance(
                saved_scenes,
                list,
            ):

                final_scene_count = len(
                    saved_scenes
                )

    except Exception as error:

        print(
            "Warning: Could not read "
            "final plan summary:"
        )

        print(
            error
        )

    print(
        f"Title: {final_title}"
    )

    print(
        f"Duration: "
        f"{final_duration:.1f}s"
    )

    print(
        f"Scenes: "
        f"{final_scene_count}"
    )

    print()

    print(
        "Files ready:"
    )

    print(
        f"Transcript: "
        f"{transcript_txt}"
    )

    print(
        f"Transcript JSON: "
        f"{transcript_json}"
    )

    print(
        f"Plan: "
        f"{remotion_plan}"
    )

    print(
        f"Voice: "
        f"{remotion_voice}"
    )

    print(
        f"SFX index: "
        f"{sfx_index_path}"
    )

    print()

    print(
        "Open Remotion Studio and "
        "preview the composition."
    )


if __name__ == "__main__":
    main()
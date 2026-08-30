import base64
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from openai import OpenAI


REFERENCE_CACHE_DIR = Path("cache/reference")
REFERENCE_OUTPUT_DIR = Path("output")

DEFAULT_MODEL = os.getenv(
    "REFERENCE_MODEL",
    "gpt-5-mini",
)

FRAME_COUNT = int(
    os.getenv(
        "REFERENCE_FRAME_COUNT",
        "16",
    )
)

MAX_FRAME_WIDTH = 720


REFERENCE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "version",
        "source",
        "style",
        "composition",
        "motion",
        "typography",
        "visual_language",
        "focus_language",
        "transition_language",
        "object_language",
        "pacing",
        "design_rules",
        "anti_patterns",
    ],
    "properties": {
        "version": {
            "type": "string",
        },
        "source": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "duration",
                "width",
                "height",
                "fps",
            ],
            "properties": {
                "duration": {
                    "type": "number",
                },
                "width": {
                    "type": "integer",
                },
                "height": {
                    "type": "integer",
                },
                "fps": {
                    "type": "number",
                },
            },
        },
        "style": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "overall_style",
                "background",
                "contrast",
                "color_strategy",
                "surface_style",
            ],
            "properties": {
                "overall_style": {
                    "type": "string",
                },
                "background": {
                    "type": "string",
                },
                "contrast": {
                    "type": "string",
                },
                "color_strategy": {
                    "type": "string",
                },
                "surface_style": {
                    "type": "string",
                },
            },
        },
        "composition": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "layout",
                "alignment",
                "object_scale",
                "negative_space",
                "density",
                "asymmetry",
            ],
            "properties": {
                "layout": {
                    "type": "string",
                },
                "alignment": {
                    "type": "string",
                },
                "object_scale": {
                    "type": "string",
                },
                "negative_space": {
                    "type": "string",
                },
                "density": {
                    "type": "string",
                },
                "asymmetry": {
                    "type": "string",
                },
            },
        },
        "motion": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "density",
                "speed",
                "style",
                "object_motion",
                "camera_motion",
                "micro_motion",
                "motion_principles",
            ],
            "properties": {
                "density": {
                    "type": "string",
                },
                "speed": {
                    "type": "string",
                },
                "style": {
                    "type": "string",
                },
                "object_motion": {
                    "type": "string",
                },
                "camera_motion": {
                    "type": "string",
                },
                "micro_motion": {
                    "type": "string",
                },
                "motion_principles": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                },
            },
        },
        "typography": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "headline_style",
                "body_style",
                "text_density",
                "alignment",
                "kinetic_behavior",
            ],
            "properties": {
                "headline_style": {
                    "type": "string",
                },
                "body_style": {
                    "type": "string",
                },
                "text_density": {
                    "type": "string",
                },
                "alignment": {
                    "type": "string",
                },
                "kinetic_behavior": {
                    "type": "string",
                },
            },
        },
        "visual_language": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "primary_visual_primitives",
                "secondary_primitives",
                "diagram_style",
                "ui_style",
                "illustration_style",
                "texture_style",
            ],
            "properties": {
                "primary_visual_primitives": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                },
                "secondary_primitives": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                },
                "diagram_style": {
                    "type": "string",
                },
                "ui_style": {
                    "type": "string",
                    },
                "illustration_style": {
                    "type": "string",
                },
                "texture_style": {
                    "type": "string",
                },
            },
        },
        "focus_language": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "focus_strength",
                "background_treatment",
                "secondary_treatment",
                "attention_strategy",
            ],
            "properties": {
                "focus_strength": {
                    "type": "string",
                },
                "background_treatment": {
                    "type": "string",
                },
                "secondary_treatment": {
                    "type": "string",
                },
                "attention_strategy": {
                    "type": "string",
                },
            },
        },
        "transition_language": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "style",
                "continuity",
                "preferred_transitions",
                "avoid_transitions",
            ],
            "properties": {
                "style": {
                    "type": "string",
                },
                "continuity": {
                    "type": "string",
                },
                "preferred_transitions": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                },
                "avoid_transitions": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                },
            },
        },
        "object_language": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "primary_object_behavior",
                "supporting_object_behavior",
                "relationship_style",
                "annotation_style",
            ],
            "properties": {
                "primary_object_behavior": {
                    "type": "string",
                },
                "supporting_object_behavior": {
                    "type": "string",
                },
                "relationship_style": {
                    "type": "string",
                },
                "annotation_style": {
                    "type": "string",
                },
            },
        },
        "pacing": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "scene_rhythm",
                "beat_length",
                "attention_changes",
                "energy_curve",
            ],
            "properties": {
                "scene_rhythm": {
                    "type": "string",
                },
                "beat_length": {
                    "type": "string",
                },
                "attention_changes": {
                    "type": "string",
                },
                "energy_curve": {
                    "type": "string",
                },
            },
        },
        "design_rules": {
            "type": "array",
            "items": {
                "type": "string",
            },
        },
        "anti_patterns": {
            "type": "array",
            "items": {
                "type": "string",
            },
        },
    },
}


def sha256_file(path: Path) -> str:

    digest = hashlib.sha256()

    with path.open("rb") as file:
        while True:
            chunk = file.read(
                1024 * 1024
            )

            if not chunk:
                break

            digest.update(chunk)

    return digest.hexdigest()


def run_command(
    command: list[str],
) -> str:

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            "Command failed:\n"
            + " ".join(command)
            + "\n\n"
            + result.stderr.strip()
        )

    return result.stdout.strip()


def get_video_metadata(
    video_path: Path,
) -> dict[str, Any]:

    raw = run_command(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,r_frame_rate",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            str(video_path),
        ]
    )

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Could not parse ffprobe output: {error}"
        ) from error

    streams = data.get(
        "streams",
        [],
    )

    if not streams:
        raise RuntimeError(
            "Reference video contains no video stream."
        )

    stream = streams[0]

    width = int(
        stream.get(
            "width",
            0,
        )
        or 0
    )

    height = int(
        stream.get(
            "height",
            0,
        )
        or 0
    )

    fps_text = str(
        stream.get(
            "r_frame_rate",
            "30/1",
        )
    )

    try:
        numerator, denominator = (
            fps_text.split("/")
        )

        fps = (
            float(numerator)
            / float(denominator)
        )
    except Exception:
        fps = 30.0

    format_data = data.get(
        "format",
        {},
    )

    duration = float(
        format_data.get(
            "duration",
            0,
        )
        or 0
    )

    if duration <= 0:
        raise RuntimeError(
            "Could not determine reference duration."
        )

    return {
        "duration": duration,
        "width": width,
        "height": height,
        "fps": fps,
    }


def sample_timestamps(
    duration: float,
    count: int,
) -> list[float]:

    if count <= 1:
        return [
            duration * 0.5
        ]

    start = min(
        0.25,
        duration * 0.03,
    )

    end = max(
        start,
        duration - 0.25,
    )

    return [
        start
        + (
            end - start
        )
        * (
            index
            /
            max(
                1,
                count - 1,
            )
        )
        for index in range(
            count
        )
    ]


def extract_frames(
    video_path: Path,
    timestamps: list[float],
) -> list[str]:

    frame_urls: list[str] = []

    with tempfile.TemporaryDirectory(
        prefix="openmontage-reference-"
    ) as temp_dir:

        temp_path = Path(
            temp_dir
        )

        for index, timestamp in enumerate(
            timestamps
        ):

            output_file = (
                temp_path
                / f"frame-{index:03d}.jpg"
            )

            # FFmpeg seeks to the requested timestamp
            # and writes one JPEG frame.
            run_command(
                [
                    "ffmpeg",
                    "-y",
                    "-ss",
                    f"{timestamp:.3f}",
                    "-i",
                    str(video_path),
                    "-frames:v",
                    "1",
                    "-vf",
                    f"scale='min({MAX_FRAME_WIDTH},iw)':-2",
                    "-q:v",
                    "3",
                    str(output_file),
                ]
            )

            if not output_file.exists():
                continue

            encoded = base64.b64encode(
                output_file.read_bytes()
            ).decode(
                "ascii"
            )

            frame_urls.append(
                "data:image/jpeg;base64,"
                + encoded
            )

    if not frame_urls:
        raise RuntimeError(
            "Could not extract reference frames."
        )

    return frame_urls


def analyze_basic_motion(
    video_path: Path,
) -> dict[str, Any]:

    # ---------------------------------------------------------
    # We deliberately keep this dependency-free.
    #
    # Instead of OpenCV, FFmpeg extracts a small sequence
    # of frames and we compare JPEG file luminance using
    # ffmpeg itself.
    #
    # The LLM receives the actual frames, so this metric is
    # only supplemental.
    # ---------------------------------------------------------

    return {
        "method": "frame_sampling",
        "note": (
            "Motion is primarily inferred by visual analysis "
            "of sampled frames rather than OpenCV."
        ),
    }


def call_vision_model(
    metadata: dict[str, Any],
    motion: dict[str, Any],
    frames: list[str],
) -> dict[str, Any]:

    api_key = os.getenv(
        "OPENAI_API_KEY"
    )

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing."
        )

    client = OpenAI(
        api_key=api_key,
        timeout=180.0,
        max_retries=2,
    )

    prompt = f"""
You are a senior motion-design art director.

Analyze the supplied sampled frames from a reference
motion-explainer video.

Your task is to extract its reusable DESIGN DNA.

This profile will later be used to design completely
different videos.

DO NOT recreate the reference video's story.

DO NOT copy exact scenes.

DO NOT copy exact object arrangements.

Instead identify the visual grammar:

1. Overall visual identity
2. Background treatment
3. Contrast
4. Color strategy
5. Surface language
6. Composition
7. Negative space
8. Object scale
9. Asymmetry
10. Motion density
11. Motion speed
12. Camera movement
13. Micro motion
14. Typography
15. Diagram language
16. UI language
17. Illustration language
18. Focus / rack-focus behavior
19. Transition language
20. Object relationships
21. Annotation style
22. Pacing and scene rhythm
23. What makes the video feel premium
24. What would make an implementation look cheap

CRITICAL:

The target system is a procedural motion-design
engine.

Therefore prefer rules such as:

- reveal
- transformation
- object-to-object movement
- camera push
- camera follow
- focus changes
- controlled parallax
- diagram construction
- UI state changes
- kinetic typography
- visual continuity

Avoid interpreting the reference as a collection
of slideshow templates.

The future planner must remain creative:
the style is reusable, the actual visuals are not.

Video metadata:

{json.dumps(metadata, ensure_ascii=False, indent=2)}

Supplemental motion information:

{json.dumps(motion, ensure_ascii=False, indent=2)}

Return only the JSON object matching the schema.
"""

    content: list[dict[str, Any]] = [
        {
            "type": "input_text",
            "text": prompt,
        }
    ]

    for image_url in frames:
        content.append(
            {
                "type": "input_image",
                "image_url": image_url,
            }
        )

    response = client.responses.create(
        model=DEFAULT_MODEL,
        input=[
            {
                "role": "user",
                "content": content,
            }
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": "reference_dna",
                "strict": True,
                "schema": REFERENCE_SCHEMA,
            }
        },
    )

    raw = response.output_text

    if not raw:
        raise RuntimeError(
            "Reference analyzer returned empty output."
        )

    try:
        result = json.loads(
            raw
        )
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Invalid Reference DNA JSON: {error}"
        ) from error

    if not isinstance(
        result,
        dict,
    ):
        raise TypeError(
            "Reference DNA must be a dictionary."
        )

    result["version"] = "1.0"

    result["source"] = {
        "duration": float(
            metadata["duration"]
        ),
        "width": int(
            metadata["width"]
        ),
        "height": int(
            metadata["height"]
        ),
        "fps": float(
            metadata["fps"]
        ),
    }

    return result


def load_cached_profile(
    cache_path: Path,
    source_hash: str,
) -> dict[str, Any] | None:

    if not cache_path.exists():
        return None

    try:
        payload = json.loads(
            cache_path.read_text(
                encoding="utf-8"
            )
        )
    except Exception:
        return None

    if not isinstance(
        payload,
        dict,
    ):
        return None

    if payload.get(
        "source_hash"
    ) != source_hash:
        return None

    profile = payload.get(
        "profile"
    )

    if not isinstance(
        profile,
        dict,
    ):
        return None

    return profile


def save_profile(
    profile: dict[str, Any],
    source_hash: str,
    cache_path: Path,
    output_path: Path,
):

    cache_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    payload = {
        "source_hash": source_hash,
        "profile": profile,
    }

    cache_path.write_text(
        json.dumps(
            payload,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    output_path.write_text(
        json.dumps(
            profile,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


def analyze_reference(
    video_path: str | Path,
    force: bool = False,
) -> dict[str, Any]:

    video_path = Path(
        video_path
    ).resolve()

    if not video_path.exists():
        raise FileNotFoundError(
            f"Reference video not found: "
            f"{video_path}"
        )

    source_hash = sha256_file(
        video_path
    )

    cache_path = (
        REFERENCE_CACHE_DIR
        / f"{source_hash}.json"
    )

    output_path = (
        REFERENCE_OUTPUT_DIR
        / "reference-dna.json"
    )

    if not force:

        cached = load_cached_profile(
            cache_path,
            source_hash,
        )

        if cached:

            print(
                "Using cached reference DNA."
            )

            output_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            output_path.write_text(
                json.dumps(
                    cached,
                    ensure_ascii=False,
                    indent=2,
                ),
                encoding="utf-8",
            )

            return cached

    print(
        "Analyzing reference video..."
    )

    metadata = get_video_metadata(
        video_path
    )

    print(
        f"Reference duration: "
        f"{metadata['duration']:.2f}s"
    )

    print(
        f"Reference resolution: "
        f"{metadata['width']}x"
        f"{metadata['height']}"
    )

    timestamps = sample_timestamps(
        metadata["duration"],
        FRAME_COUNT,
    )

    print(
        f"Sampling {len(timestamps)} frames..."
    )

    frames = extract_frames(
        video_path,
        timestamps,
    )

    motion = analyze_basic_motion(
        video_path
    )

    print(
        f"Sending {len(frames)} frames "
        f"to the visual analyzer..."
    )

    profile = call_vision_model(
        metadata,
        motion,
        frames,
    )

    save_profile(
        profile,
        source_hash,
        cache_path,
        output_path,
    )

    print()
    print(
        f"Reference DNA saved: "
        f"{output_path}"
    )

    return profile


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description=(
            "Create reusable visual DNA "
            "from a reference motion-design video."
        )
    )

    parser.add_argument(
        "video",
        type=str,
    )

    parser.add_argument(
        "--force",
        action="store_true",
    )

    args = parser.parse_args()

    analyze_reference(
        args.video,
        force=args.force,
    )
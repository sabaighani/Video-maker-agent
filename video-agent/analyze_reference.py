import argparse
from pathlib import Path

from dotenv import load_dotenv

from reference_analyzer import (
    analyze_reference,
)


# ------------------------------------------------------------
# Load .env BEFORE importing/calling anything that needs
# OPENAI_API_KEY.
# ------------------------------------------------------------

PROJECT_DIR = Path(
    __file__
).resolve().parent

ENV_PATH = PROJECT_DIR / ".env"

load_dotenv(
    ENV_PATH
)


DEFAULT_REFERENCE = (
    PROJECT_DIR
    / "input"
    / "reference.mp4"
)


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Analyze a reference motion-design "
            "video and create reusable Reference DNA."
        )
    )

    parser.add_argument(
        "--video",
        type=str,
        default=str(
            DEFAULT_REFERENCE
        ),
        help=(
            "Path to reference video. "
            "Defaults to input/reference.mp4"
        ),
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help=(
            "Ignore cached Reference DNA "
            "and analyze the video again."
        ),
    )

    args = parser.parse_args()

    print()
    print("=" * 60)
    print(
        "OPENMONTAGE REFERENCE ANALYZER"
    )
    print("=" * 60)
    print()

    print(
        f"Reference: {args.video}"
    )

    # Helpful diagnostic.
    # We don't print the secret key itself.
    import os

    if os.getenv(
        "OPENAI_API_KEY"
    ):
        print(
            "OpenAI API key: loaded"
        )
    else:
        print(
            "OpenAI API key: NOT loaded"
        )
        print(
            f"Expected .env: {ENV_PATH}"
        )

    profile = analyze_reference(
        args.video,
        force=args.force,
    )

    print()
    print(
        "=" * 60
    )
    print(
        "REFERENCE DNA READY"
    )
    print(
        "=" * 60
    )
    print()

    print(
        "File:"
    )
    print(
        PROJECT_DIR
        / "output"
        / "reference-dna.json"
    )

    print()

    style = profile.get(
        "style",
        {},
    )

    motion = profile.get(
        "motion",
        {},
    )

    composition = profile.get(
        "composition",
        {},
    )

    print(
        f"Style: "
        f"{style.get('overall_style', '')}"
    )

    print(
        f"Motion: "
        f"{motion.get('style', '')}"
    )

    print(
        f"Composition: "
        f"{composition.get('layout', '')}"
    )

    print()
    print(
        "Reference analysis completed successfully."
    )


if __name__ == "__main__":
    main()
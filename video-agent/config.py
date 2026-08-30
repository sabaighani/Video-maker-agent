from pathlib import Path


ROOT = Path(__file__).resolve().parent

INPUT_DIR = ROOT / "input"
OUTPUT_DIR = ROOT / "output"
CACHE_DIR = ROOT / "cache"

TRANSCRIPT_CACHE_DIR = CACHE_DIR / "transcripts"
PLAN_CACHE_DIR = CACHE_DIR / "plans"
ASSET_CACHE_DIR = CACHE_DIR / "assets"
GENERATED_CACHE_DIR = CACHE_DIR / "generated"

REMOTION_ROOT = ROOT.parent / "remotion-composer"

REMOTION_PUBLIC = REMOTION_ROOT / "public"
REMOTION_GENERATED = REMOTION_PUBLIC / "generated"

REMOTION_IMAGES = REMOTION_PUBLIC / "assets" / "images"
REMOTION_SFX = REMOTION_PUBLIC / "assets" / "sfx"


STYLE_VERSION = "motion-explainer-v1"


def ensure_directories():
    directories = [
        INPUT_DIR,
        OUTPUT_DIR,
        CACHE_DIR,
        TRANSCRIPT_CACHE_DIR,
        PLAN_CACHE_DIR,
        ASSET_CACHE_DIR,
        GENERATED_CACHE_DIR,
        REMOTION_PUBLIC,
        REMOTION_GENERATED,
        REMOTION_IMAGES,
        REMOTION_SFX,
        REMOTION_SFX / "whoosh",
        REMOTION_SFX / "click",
        REMOTION_SFX / "impact",
        REMOTION_SFX / "digital",
        REMOTION_SFX / "glitch",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
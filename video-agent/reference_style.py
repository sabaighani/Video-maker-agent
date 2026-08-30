import hashlib
import json
from pathlib import Path
from typing import Any


PROJECT_DIR = (
    Path(__file__).resolve().parent
)

REFERENCE_DNA_PATH = (
    PROJECT_DIR
    / "output"
    / "reference-dna.json"
)


def reference_dna_hash() -> str:

    if not REFERENCE_DNA_PATH.exists():
        return "NO_REFERENCE_DNA"

    digest = hashlib.sha256()

    with REFERENCE_DNA_PATH.open(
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


def load_reference_dna(
    path: str | Path | None = None,
) -> dict[str, Any] | None:

    target = (
        Path(path).resolve()
        if path
        else REFERENCE_DNA_PATH
    )

    if not target.exists():
        return None

    try:

        data = json.loads(
            target.read_text(
                encoding="utf-8"
            )
        )

    except Exception as error:

        print(
            "Reference DNA read failed:"
            f" {error}"
        )

        return None

    if not isinstance(
        data,
        dict,
    ):
        return None

    return data


def reference_dna_to_prompt(
    dna: dict[str, Any] | None,
) -> str:

    if not dna:

        return """
No reference visual DNA is currently available.

Design a premium motion-explainer visual language yourself.
Prefer continuous motion, semantic visual metaphors,
large readable objects, strong focus hierarchy and
non-slideshow compositions.
""".strip()

    style = dna.get(
        "style",
        {},
    )

    composition = dna.get(
        "composition",
        {},
    )

    motion = dna.get(
        "motion",
        {},
    )

    typography = dna.get(
        "typography",
        {},
    )

    visual_language = dna.get(
        "visual_language",
        {},
    )

    focus = dna.get(
        "focus_language",
        {},
    )

    transition = dna.get(
        "transition_language",
        {},
    )

    objects = dna.get(
        "object_language",
        {},
    )

    pacing = dna.get(
        "pacing",
        {},
    )

    rules = dna.get(
        "design_rules",
        [],
    )

    anti_patterns = dna.get(
        "anti_patterns",
        [],
    )

    lines = []

    lines.append(
        "REFERENCE DESIGN DNA"
    )

    lines.append(
        "Use this as reusable visual grammar, "
        "NOT as a storyboard template."
    )

    lines.append(
        "The new video must invent fresh visual "
        "metaphors and object relationships."
    )

    lines.append("")

    lines.append("STYLE")

    lines.append(
        f"overall_style: "
        f"{style.get('overall_style', '')}"
    )

    lines.append(
        f"background: "
        f"{style.get('background', '')}"
    )

    lines.append(
        f"contrast: "
        f"{style.get('contrast', '')}"
    )

    lines.append(
        f"color_strategy: "
        f"{style.get('color_strategy', '')}"
    )

    lines.append(
        f"surface_style: "
        f"{style.get('surface_style', '')}"
    )

    lines.append("")

    lines.append("COMPOSITION")

    lines.append(
        f"layout: "
        f"{composition.get('layout', '')}"
    )

    lines.append(
        f"alignment: "
        f"{composition.get('alignment', '')}"
    )

    lines.append(
        f"object_scale: "
        f"{composition.get('object_scale', '')}"
    )

    lines.append(
        f"negative_space: "
        f"{composition.get('negative_space', '')}"
    )

    lines.append(
        f"density: "
        f"{composition.get('density', '')}"
    )

    lines.append(
        f"asymmetry: "
        f"{composition.get('asymmetry', '')}"
    )

    lines.append("")

    lines.append("MOTION")

    lines.append(
        f"density: "
        f"{motion.get('density', '')}"
    )

    lines.append(
        f"speed: "
        f"{motion.get('speed', '')}"
    )

    lines.append(
        f"style: "
        f"{motion.get('style', '')}"
    )

    lines.append(
        f"object_motion: "
        f"{motion.get('object_motion', '')}"
    )

    lines.append(
        f"camera_motion: "
        f"{motion.get('camera_motion', '')}"
    )

    lines.append(
        f"micro_motion: "
        f"{motion.get('micro_motion', '')}"
    )

    principles = motion.get(
        "motion_principles",
        [],
    )

    if isinstance(
        principles,
        list,
    ):
        for principle in principles:

            lines.append(
                f"principle: {principle}"
            )

    lines.append("")

    lines.append("TYPOGRAPHY")

    lines.append(
        f"headline_style: "
        f"{typography.get('headline_style', '')}"
    )

    lines.append(
        f"body_style: "
        f"{typography.get('body_style', '')}"
    )

    lines.append(
        f"text_density: "
        f"{typography.get('text_density', '')}"
    )

    lines.append(
        f"alignment: "
        f"{typography.get('alignment', '')}"
    )

    lines.append(
        f"kinetic_behavior: "
        f"{typography.get('kinetic_behavior', '')}"
    )

    lines.append("")

    lines.append("VISUAL LANGUAGE")

    primary = visual_language.get(
        "primary_visual_primitives",
        [],
    )

    if isinstance(
        primary,
        list,
    ):
        for item in primary:

            lines.append(
                f"primary_primitive: {item}"
            )

    secondary = visual_language.get(
        "secondary_primitives",
        [],
    )

    if isinstance(
        secondary,
        list,
    ):
        for item in secondary:

            lines.append(
                f"secondary_primitive: {item}"
            )

    lines.append(
        f"diagram_style: "
        f"{visual_language.get('diagram_style', '')}"
    )

    lines.append(
        f"ui_style: "
        f"{visual_language.get('ui_style', '')}"
    )

    lines.append(
        f"illustration_style: "
        f"{visual_language.get('illustration_style', '')}"
    )

    lines.append(
        f"texture_style: "
        f"{visual_language.get('texture_style', '')}"
    )

    lines.append("")

    lines.append("FOCUS")

    lines.append(
        f"focus_strength: "
        f"{focus.get('focus_strength', '')}"
    )

    lines.append(
        f"background_treatment: "
        f"{focus.get('background_treatment', '')}"
    )

    lines.append(
        f"secondary_treatment: "
        f"{focus.get('secondary_treatment', '')}"
    )

    lines.append(
        f"attention_strategy: "
        f"{focus.get('attention_strategy', '')}"
    )

    lines.append("")

    lines.append("TRANSITIONS")

    lines.append(
        f"style: "
        f"{transition.get('style', '')}"
    )

    lines.append(
        f"continuity: "
        f"{transition.get('continuity', '')}"
    )

    preferred = transition.get(
        "preferred_transitions",
        [],
    )

    if isinstance(
        preferred,
        list,
    ):
        for item in preferred:

            lines.append(
                f"prefer: {item}"
            )

    avoided = transition.get(
        "avoid_transitions",
        [],
    )

    if isinstance(
        avoided,
        list,
    ):
        for item in avoided:

            lines.append(
                f"avoid: {item}"
            )

    lines.append("")

    lines.append("OBJECT LANGUAGE")

    lines.append(
        f"primary_object_behavior: "
        f"{objects.get('primary_object_behavior', '')}"
    )

    lines.append(
        f"supporting_object_behavior: "
        f"{objects.get('supporting_object_behavior', '')}"
    )

    lines.append(
        f"relationship_style: "
        f"{objects.get('relationship_style', '')}"
    )

    lines.append(
        f"annotation_style: "
        f"{objects.get('annotation_style', '')}"
    )

    lines.append("")

    lines.append("PACING")

    lines.append(
        f"scene_rhythm: "
        f"{pacing.get('scene_rhythm', '')}"
    )

    lines.append(
        f"beat_length: "
        f"{pacing.get('beat_length', '')}"
    )

    lines.append(
        f"attention_changes: "
        f"{pacing.get('attention_changes', '')}"
    )

    lines.append(
        f"energy_curve: "
        f"{pacing.get('energy_curve', '')}"
    )

    lines.append("")

    lines.append("DESIGN RULES")

    if isinstance(
        rules,
        list,
    ):

        for rule in rules:

            lines.append(
                f"- {rule}"
            )

    lines.append("")

    lines.append("ANTI-PATTERNS")

    if isinstance(
        anti_patterns,
        list,
    ):

        for item in anti_patterns:

            lines.append(
                f"- {item}"
            )

    lines.append("")

    lines.append(
        "CRITICAL:"
    )

    lines.append(
        "The reference controls design language, "
        "not content. Invent new visuals for every "
        "new narration."
    )

    return "\n".join(
        lines
    )


def load_reference_prompt() -> str:

    dna = load_reference_dna()

    return reference_dna_to_prompt(
        dna
    )
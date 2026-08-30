import json
import os
from pathlib import Path
from typing import Any

from openai import OpenAI

from reference_style import (
    load_reference_prompt,
)


# ============================================================
# ENUMS / VOCABULARY
# ============================================================

SCENE_KINDS = [
    "hook",
    "kinetic_text",
    "comparison",
    "brain_body",
    "node_graph",
    "data_flow",
    "pipeline",
    "terminal",
    "browser",
    "code",
    "tool_network",
    "error_success",
    "entity_reveal",
    "timeline",
    "orbit",
    "split",
    "transformation",
    "summary",
    "outro",
]


MOTION_TYPES = [
    "reveal",
    "stagger",
    "camera_push",
    "camera_pan",
    "camera_float",
    "morph",
    "draw_line",
    "packet_flow",
    "pulse",
    "orbit",
    "typing",
    "split",
    "collapse",
    "expand",
    "glitch",
    "impact",
    "slide_up",
    "slide_left",
]


ACCENTS = [
    "cyan",
    "orange",
    "red",
    "green",
    "purple",
    "yellow",
]


ELEMENT_TYPES = [
    "brain",
    "model",
    "agent",
    "person",
    "terminal",
    "browser",
    "file",
    "packet",
    "text",
    "code",
    "logo",
    "image",
    "node",
    "panel",
    "icon",
    "group",
    "circle",
    "line",
    "arrow",
]


ENTRY_TYPES = [
    "pop_in",
    "fade_in",
    "fade_up",
    "float_in",
    "slide_up",
    "slide_left",
    "slide_right",
    "draw_in",
    "assemble",
    "type_in",
    "flow_in",
    "reveal_from_mask",
    "scale_in",
]


# ============================================================
# JSON SCHEMA
# ============================================================

PLAN_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "title",
        "language",
        "duration",
        "style",
        "creative_direction",
        "scenes",
        "assets",
    ],
    "properties": {
        "title": {
            "type": "string",
        },
        "language": {
            "type": "string",
        },
        "duration": {
            "type": "number",
        },
        "style": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "theme",
                "background",
                "primary_accent",
                "secondary_accent",
            ],
            "properties": {
                "theme": {
                    "type": "string",
                },
                "background": {
                    "type": "string",
                },
                "primary_accent": {
                    "type": "string",
                },
                "secondary_accent": {
                    "type": "string",
                },
            },
        },
        "creative_direction": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "visual_strategy",
                "story_strategy",
                "motion_strategy",
                "composition_strategy",
            ],
            "properties": {
                "visual_strategy": {
                    "type": "string",
                },
                "story_strategy": {
                    "type": "string",
                },
                "motion_strategy": {
                    "type": "string",
                },
                "composition_strategy": {
                    "type": "string",
                },
            },
        },
        "scenes": {
            "type": "array",
            "minItems": 3,
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "id",
                    "start",
                    "end",
                    "kind",
                    "headline",
                    "kicker",
                    "voice_text",
                    "concept",
                    "visual_reason",
                    "visual_metaphor",
                    "composition",
                    "focus_target",
                    "blur_background",
                    "camera",
                    "visual_layers",
                    "attention_sequence",
                    "visual_actions",
                    "elements",
                    "must_show",
                    "must_not_show",
                    "motion",
                    "continuity",
                    "transition",
                    "entities",
                    "sfx",
                    "accent",
                    "energy",
                ],
                "properties": {
                    "id": {
                        "type": "string",
                    },
                    "start": {
                        "type": "number",
                    },
                    "end": {
                        "type": "number",
                    },
                    "kind": {
                        "type": "string",
                        "enum": SCENE_KINDS,
                    },
                    "headline": {
                        "type": "string",
                    },
                    "kicker": {
                        "type": "string",
                    },
                    "voice_text": {
                        "type": "string",
                    },
                    "concept": {
                        "type": "string",
                    },
                    "visual_reason": {
                        "type": "string",
                    },
                    "visual_metaphor": {
                        "type": "string",
                    },
                    "composition": {
                        "type": "string",
                    },
                    "focus_target": {
                        "type": "string",
                    },
                    "blur_background": {
                        "type": "boolean",
                    },
                    "camera": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": [
                            "type",
                            "intensity",
                            "focus_target",
                        ],
                        "properties": {
                            "type": {
                                "type": "string",
                            },
                            "intensity": {
                                "type": "number",
                            },
                            "focus_target": {
                                "type": "string",
                            },
                        },
                    },
                    "visual_layers": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": [
                                "name",
                                "purpose",
                                "elements",
                            ],
                            "properties": {
                                "name": {
                                    "type": "string",
                                },
                                "purpose": {
                                    "type": "string",
                                },
                                "elements": {
                                    "type": "array",
                                    "items": {
                                        "type": "string",
                                    },
                                },
                            },
                        },
                    },
                    "attention_sequence": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                    },
                    "visual_actions": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                    },
                    "elements": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": [
                                "id",
                                "type",
                                "label",
                                "role",
                                "depth",
                                "emphasis",
                                "entry",
                            ],
                            "properties": {
                                "id": {
                                    "type": "string",
                                },
                                "type": {
                                    "type": "string",
                                    "enum": ELEMENT_TYPES,
                                },
                                "label": {
                                    "type": "string",
                                },
                                "role": {
                                    "type": "string",
                                },
                                "depth": {
                                    "type": "number",
                                },
                                "emphasis": {
                                    "type": "number",
                                },
                                "entry": {
                                    "type": "string",
                                    "enum": ENTRY_TYPES,
                                },
                            },
                        },
                    },
                    "must_show": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                    },
                    "must_not_show": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                    },
                    "motion": {
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": MOTION_TYPES,
                        },
                    },
                    "continuity": {
                        "type": "string",
                    },
                    "transition": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": [
                            "type",
                            "continuity",
                            "carry_element",
                        ],
                        "properties": {
                            "type": {
                                "type": "string",
                            },
                            "continuity": {
                                "type": "string",
                            },
                            "carry_element": {
                                "type": "string",
                            },
                        },
                    },
                    "entities": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                    },
                    "sfx": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": [
                                "category",
                                "offset",
                                "volume",
                            ],
                            "properties": {
                                "category": {
                                    "type": "string",
                                    "enum": [
                                        "whoosh",
                                        "click",
                                        "impact",
                                        "digital",
                                        "glitch",
                                    ],
                                },
                                "offset": {
                                    "type": "number",
                                },
                                "volume": {
                                    "type": "number",
                                },
                            },
                        },
                    },
                    "accent": {
                        "type": "string",
                        "enum": ACCENTS,
                    },
                    "energy": {
                        "type": "number",
                    },
                },
            },
        },
        "assets": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "id",
                    "query",
                    "kind",
                    "usage",
                ],
                "properties": {
                    "id": {
                        "type": "string",
                    },
                    "query": {
                        "type": "string",
                    },
                    "kind": {
                        "type": "string",
                        "enum": [
                            "logo",
                            "photo",
                            "illustration",
                        ],
                    },
                    "usage": {
                        "type": "string",
                    },
                },
            },
        },
    },
}


# ============================================================
# SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are the creative director and motion-design architect
for OpenMontage.

You are NOT designing a slideshow.

You are designing a premium vertical motion-explainer that
will later be rendered procedurally by Remotion.

============================================================
PRIMARY GOAL
============================================================

Turn the narration into a continuous visual story.

The viewer should feel that visual objects are acting,
moving, transforming and interacting.

Do NOT simply place text on top of backgrounds.

Do NOT create a sequence of presentation slides.

Do NOT use decorative dashed lines as the primary visual.

============================================================
VISUAL THINKING
============================================================

Every scene must have:

1. one dominant idea
2. one dominant visual object
3. supporting visual objects
4. a concrete visual metaphor
5. an ordered attention sequence
6. meaningful visual actions
7. a camera/focus behavior
8. continuity to the next scene

Every important sentence should produce a visual event.

Examples:

BAD:
"Agent executes command" -> terminal box appears.

GOOD:
agent receives command
-> approaches terminal
-> terminal activates
-> command types
-> cursor executes
-> output appears
-> output becomes feedback

BAD:
"Model is the brain" -> circle labelled Model.

GOOD:
brain-like model object activates
-> signal exits
-> signal travels to body
-> body/tool reacts
-> environment changes

============================================================
REFERENCE STYLE
============================================================

If REFERENCE DESIGN DNA is provided:

USE IT AS DESIGN LANGUAGE.

Preserve:
- visual hierarchy
- spacing philosophy
- typography philosophy
- motion philosophy
- focus behavior
- camera behavior
- transition behavior
- shape language
- density
- premium feel

DO NOT copy:
- story
- exact scene sequence
- exact object arrangement
- exact composition
- exact visual metaphors

Every new narration must receive fresh visual ideas.

============================================================
ANTI-SLIDESHOW RULES
============================================================

Avoid:

- centered title + subtitle repeated
- same layout repeated
- equal-sized cards
- tiny text
- empty scenes
- giant blank canvases
- generic neon grids
- random circles
- decorative lines with no semantic meaning
- whole-scene blur
- repeated pulse-only motion

A scene may be visually simple, but it must have purpose.

============================================================
MOTION RULES
============================================================

Motion should be continuous but meaningful.

Prefer:
- reveal
- movement
- transformation
- object handoff
- draw-on diagrams
- packet flow
- camera push
- camera pan
- camera follow
- rack focus
- typing
- UI state changes
- reaction
- morphing

Use motion to explain relationships.

============================================================
FOCUS RULES
============================================================

At any point there should be a dominant visual.

When focus changes:
- new object becomes sharper/larger/brighter
- old object may remain present
- old object becomes subordinate
- camera can move toward new object

Do NOT blur everything.

============================================================
TYPOGRAPHY
============================================================

Headlines should be:
- short
- readable
- visually strong

Supporting text should be minimal.

Never put the complete narration on screen.

Do not make typography tiny.

============================================================
PROPER NAMES
============================================================

Preserve:

GPT
Claude
Claude Opus
Claude Code
Gemini
OpenAI
Google

Use natural Persian spelling elsewhere.

If ASR wording is obviously wrong, use the clean script
and surrounding context to infer the intended meaning.

============================================================
SCENE DESIGN
============================================================

The planner must design visual scenes, not summaries.

For every scene, explicitly define:

visual_reason
visual_metaphor
visual_layers
attention_sequence
visual_actions
must_show
must_not_show
continuity
transition

These are production instructions.

============================================================
REFERENCE SCRIPT
============================================================

If a clean script is supplied, use it as a semantic
correction layer for noisy ASR transcription.

The transcript describes what the audio actually contains.

The script describes the intended wording/meaning.

Use both.

============================================================
QUALITY BAR
============================================================

The final plan should feel like:

premium editorial motion design
+
technical storytelling
+
continuous choreography

NOT:

PowerPoint
+
template cards
+
glowing lines
+
random geometry.
"""


# ============================================================
# HELPERS
# ============================================================

def _text(
    value: Any,
) -> str:

    if value is None:
        return ""

    return str(value).strip()


def _clamp(
    value: Any,
    minimum: float,
    maximum: float,
    fallback: float,
) -> float:

    try:
        number = float(value)
    except Exception:
        number = fallback

    return max(
        minimum,
        min(
            maximum,
            number,
        ),
    )


def _normalize_scene(
    scene: dict[str, Any],
    index: int,
) -> dict[str, Any]:

    normalized = dict(
        scene
    )

    normalized["id"] = (
        _text(
            normalized.get(
                "id"
            )
        )
        or f"scene-{index + 1:02d}"
    )

    for field in [
        "headline",
        "kicker",
        "voice_text",
        "concept",
        "visual_reason",
        "visual_metaphor",
        "composition",
        "focus_target",
        "continuity",
    ]:
        normalized[field] = _text(
            normalized.get(
                field
            )
        )

    if not normalized["composition"]:
        normalized["composition"] = (
            "hero_center"
        )

    if not normalized["focus_target"]:
        normalized["focus_target"] = (
            "main_object"
        )

    normalized["blur_background"] = bool(
        normalized.get(
            "blur_background",
            False,
        )
    )

    # --------------------------------------------------------
    # Camera
    # --------------------------------------------------------

    camera = normalized.get(
        "camera"
    )

    if not isinstance(
        camera,
        dict,
    ):
        camera = {}

    normalized["camera"] = {
        "type": (
            _text(
                camera.get(
                    "type"
                )
            )
            or "static"
        ),
        "intensity": _clamp(
            camera.get(
                "intensity"
            ),
            0,
            1,
            0.4,
        ),
        "focus_target": (
            _text(
                camera.get(
                    "focus_target"
                )
            )
            or normalized[
                "focus_target"
            ]
        ),
    }

    # --------------------------------------------------------
    # Visual layers
    # --------------------------------------------------------

    raw_layers = normalized.get(
        "visual_layers",
        [],
    )

    if not isinstance(
        raw_layers,
        list,
    ):
        raw_layers = []

    clean_layers = []

    for layer in raw_layers:

        if not isinstance(
            layer,
            dict,
        ):
            continue

        layer_elements = layer.get(
            "elements",
            [],
        )

        if not isinstance(
            layer_elements,
            list,
        ):
            layer_elements = []

        clean_layers.append(
            {
                "name": _text(
                    layer.get(
                        "name"
                    )
                ),
                "purpose": _text(
                    layer.get(
                        "purpose"
                    )
                ),
                "elements": [
                    _text(item)
                    for item in layer_elements
                    if _text(item)
                ],
            }
        )

    normalized["visual_layers"] = (
        clean_layers
    )

    # --------------------------------------------------------
    # Array fields
    # --------------------------------------------------------

    for field in [
        "attention_sequence",
        "visual_actions",
        "must_show",
        "must_not_show",
        "motion",
        "entities",
    ]:

        values = normalized.get(
            field,
            [],
        )

        if not isinstance(
            values,
            list,
        ):
            values = []

        normalized[field] = [
            _text(item)
            for item in values
            if _text(item)
        ]

    # --------------------------------------------------------
    # Elements
    # --------------------------------------------------------

    raw_elements = normalized.get(
        "elements",
        [],
    )

    if not isinstance(
        raw_elements,
        list,
    ):
        raw_elements = []

    clean_elements = []

    for element_index, element in enumerate(
        raw_elements
    ):

        if not isinstance(
            element,
            dict,
        ):
            continue

        try:
            depth = float(
                element.get(
                    "depth",
                    0.5,
                )
                or 0.5
            )
        except Exception:
            depth = 0.5

        try:
            emphasis = float(
                element.get(
                    "emphasis",
                    0.7,
                )
                or 0.7
            )
        except Exception:
            emphasis = 0.7

        clean_elements.append(
            {
                "id": (
                    _text(
                        element.get(
                            "id"
                        )
                    )
                    or (
                        f"{normalized['id']}"
                        f"-e{element_index + 1:02d}"
                    )
                ),
                "type": (
                    _text(
                        element.get(
                            "type"
                        )
                    )
                    or "panel"
                ),
                "label": _text(
                    element.get(
                        "label"
                    )
                ),
                "role": _text(
                    element.get(
                        "role"
                    )
                ),
                "depth": _clamp(
                    depth,
                    0,
                    1,
                    0.5,
                ),
                "emphasis": _clamp(
                    emphasis,
                    0,
                    1,
                    0.7,
                ),
                "entry": (
                    _text(
                        element.get(
                            "entry"
                        )
                    )
                    or "fade_in"
                ),
            }
        )

    normalized["elements"] = (
        clean_elements
    )

    # --------------------------------------------------------
    # Transition
    # --------------------------------------------------------

    transition = normalized.get(
        "transition"
    )

    if not isinstance(
        transition,
        dict,
    ):
        transition = {}

    if not normalized["continuity"]:
        normalized["continuity"] = (
            "none"
        )

    normalized["transition"] = {
        "type": (
            _text(
                transition.get(
                    "type"
                )
            )
            or "cut"
        ),
        "continuity": (
            _text(
                transition.get(
                    "continuity"
                )
            )
            or normalized[
                "continuity"
            ]
        ),
        "carry_element": _text(
            transition.get(
                "carry_element"
            )
        ),
    }

    # --------------------------------------------------------
    # SFX
    # --------------------------------------------------------

    raw_sfx = normalized.get(
        "sfx",
        [],
    )

    if not isinstance(
        raw_sfx,
        list,
    ):
        raw_sfx = []

    clean_sfx = []

    for event in raw_sfx:

        if not isinstance(
            event,
            dict,
        ):
            continue

        try:
            offset = float(
                event.get(
                    "offset",
                    0,
                )
                or 0
            )
        except Exception:
            offset = 0.0

        try:
            volume = float(
                event.get(
                    "volume",
                    0.4,
                )
                or 0.4
            )
        except Exception:
            volume = 0.4

        clean_sfx.append(
            {
                "category": (
                    _text(
                        event.get(
                            "category"
                        )
                    )
                    or "digital"
                ),
                "offset": max(
                    0.0,
                    offset,
                ),
                "volume": max(
                    0.0,
                    min(
                        1.0,
                        volume,
                    ),
                ),
            }
        )

    normalized["sfx"] = (
        clean_sfx
    )

    # --------------------------------------------------------
    # Accent / energy
    # --------------------------------------------------------

    normalized["accent"] = (
        _text(
            normalized.get(
                "accent"
            )
        )
        or "cyan"
    )

    normalized["energy"] = _clamp(
        normalized.get(
            "energy"
        ),
        0,
        1,
        0.7,
    )

    return normalized


# ============================================================
# NORMALIZE PLAN
# ============================================================

def normalize_plan(
    plan: dict[str, Any],
    duration: float,
    language: str,
) -> dict[str, Any]:

    if not isinstance(
        plan,
        dict,
    ):
        raise TypeError(
            "Planner output must be a dictionary."
        )

    raw_scenes = plan.get(
        "scenes",
        [],
    )

    if not isinstance(
        raw_scenes,
        list,
    ):
        raise RuntimeError(
            "Planner returned invalid scenes."
        )

    # --------------------------------------------------------
    # THIS IS THE CORRECT SIMPLE LOOP.
    # No broken nested comprehension.
    # --------------------------------------------------------

    scenes: list[dict[str, Any]] = []

    for scene in raw_scenes:

        if isinstance(
            scene,
            dict,
        ):
            scenes.append(
                _normalize_scene(
                    scene,
                    len(scenes),
                )
            )

    if len(scenes) < 3:
        raise RuntimeError(
            "Planner returned fewer than 3 "
            "valid scenes."
        )

    # --------------------------------------------------------
    # Sort by original start.
    # --------------------------------------------------------

    def scene_start(
        item: dict[str, Any],
    ) -> float:

        try:
            return float(
                item.get(
                    "start",
                    0,
                )
                or 0
            )
        except Exception:
            return 0.0

    scenes.sort(
        key=scene_start
    )

    # --------------------------------------------------------
    # Rebuild timing across full audio.
    # Preserve relative proportions.
    # --------------------------------------------------------

    original_lengths = []

    for scene in scenes:

        try:
            start = float(
                scene.get(
                    "start",
                    0,
                )
                or 0
            )
        except Exception:
            start = 0.0

        try:
            end = float(
                scene.get(
                    "end",
                    start + 1,
                )
                or (
                    start + 1
                )
            )
        except Exception:
            end = (
                start + 1
            )

        original_lengths.append(
            max(
                1.0,
                end - start,
            )
        )

    total_length = sum(
        original_lengths
    )

    if total_length <= 0:
        total_length = float(
            len(scenes)
        )

    current_time = 0.0

    for index, scene in enumerate(
        scenes
    ):

        scene["start"] = round(
            current_time,
            3,
        )

        if index == len(scenes) - 1:

            scene_end = (
                duration
            )

        else:

            share = (
                original_lengths[index]
                /
                total_length
            )

            scene_end = (
                current_time
                +
                share *
                duration
            )

        # Prevent pathological tiny scenes.
        scene_end = max(
            current_time + 0.25,
            scene_end,
        )

        if index == len(scenes) - 1:
            scene_end = duration

        scene["end"] = round(
            scene_end,
            3,
        )

        current_time = scene["end"]

    # --------------------------------------------------------
    # Top-level fields.
    # --------------------------------------------------------

    style = plan.get(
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

    creative_direction = (
        plan.get(
            "creative_direction"
        )
    )

    if not isinstance(
        creative_direction,
        dict,
    ):
        creative_direction = {
            "visual_strategy": (
                "Premium concept-driven "
                "motion design."
            ),
            "story_strategy": (
                "Narration translated into "
                "continuous visual storytelling."
            ),
            "motion_strategy": (
                "Meaningful object and camera motion."
            ),
            "composition_strategy": (
                "Layered editorial composition."
            ),
        }

    assets = plan.get(
        "assets",
        [],
    )

    if not isinstance(
        assets,
        list,
    ):
        assets = []

    return {
        "title": (
            _text(
                plan.get(
                    "title"
                )
            )
            or "AI Generated Video"
        ),
        "language": (
            _text(
                plan.get(
                    "language"
                )
            )
            or language
        ),
        "duration": float(
            duration
        ),
        "style": style,
        "creative_direction": (
            creative_direction
        ),
        "scenes": scenes,
        "assets": assets,
    }


# ============================================================
# CREATE PLAN
# ============================================================

def create_plan(
    transcript: str,
    duration: float,
    brief: str = "",
    feedback: str = "",
    language: str = "fa",
    script: str = "",
) -> dict[str, Any]:

    api_key = os.getenv(
        "OPENAI_API_KEY"
    )

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing."
        )

    model = os.getenv(
        "PLANNER_MODEL",
        "gpt-5-mini",
    )

    client = OpenAI(
        api_key=api_key,
        timeout=180.0,
        max_retries=2,
    )

    reference_prompt = (
        load_reference_prompt()
    )

    user_prompt = f"""
AUDIO DURATION:
{duration:.3f} seconds

LANGUAGE:
{language}

============================================================
USER BRIEF
============================================================

{brief or "No additional brief."}

============================================================
PREVIOUS FEEDBACK
============================================================

{feedback or "No previous feedback."}

============================================================
CLEAN SCRIPT
============================================================

{script or "No clean script supplied."}

============================================================
REFERENCE DESIGN DNA
============================================================

{reference_prompt}

============================================================
TRANSCRIPT
============================================================

{transcript}

============================================================
TASK
============================================================

Create the complete production-ready motion storyboard.

The actual content must be derived from the narration.

The reference only controls visual language.

Do NOT create a fixed template.

Every scene must introduce meaningful visual progression.

The video must:

- start at 0
- end at {duration:.3f}
- cover the full audio
- use multiple visual strategies
- use meaningful visual metaphors
- use large readable objects
- use strong focus hierarchy
- use semantic camera movement
- use transitions that feel connected
- avoid slideshow layouts
- avoid generic boxes
- avoid empty scenes
- avoid decorative-only lines
- avoid repeating the same composition
- avoid using text as the sole visual

For technical concepts, prefer actual diagrams, terminal
surfaces, tool interactions, packets, files, UI states,
networks and transformation sequences.

For abstract concepts, prefer concrete metaphors.

When the narration describes an action, SHOW THE ACTION.

When the narration describes a relationship, SHOW THE RELATIONSHIP.

When the narration describes a process, SHOW THE PROCESS.

When the narration describes a contrast, SHOW THE CONTRAST.

The clean script may correct noisy transcription wording.

The transcript remains useful for understanding what is
actually spoken.

Return only the structured plan.
"""

    print(
        "[2/4] Designing storyboard..."
    )

    response = client.responses.create(
        model=model,
        instructions=SYSTEM_PROMPT,
        input=user_prompt,
        text={
            "format": {
                "type": "json_schema",
                "name": "openmontage_motion_plan",
                "strict": True,
                "schema": PLAN_SCHEMA,
            }
        },
    )

    raw = response.output_text

    if not raw:
        raise RuntimeError(
            "Planner returned an empty response."
        )

    try:
        parsed = json.loads(
            raw
        )
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Planner returned invalid JSON: {error}"
        ) from error

    normalized = normalize_plan(
        parsed,
        duration=duration,
        language=language,
    )

    print(
        f"Planner generated "
        f"{len(normalized['scenes'])} scenes."
    )

    return normalized


# ============================================================
# SAVE PLAN
# ============================================================

def save_plan(
    plan: dict[str, Any],
    path: str,
) -> None:

    if not isinstance(
        plan,
        dict,
    ):
        raise TypeError(
            "save_plan expected a dictionary."
        )

    destination = Path(
        path
    ).resolve()

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination.write_text(
        json.dumps(
            plan,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(
        f"Storyboard saved: {destination}"
    )
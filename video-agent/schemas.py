from typing import List, Optional, Literal
from pydantic import BaseModel, Field


SceneType = Literal[
    "hero",
    "kinetic",
    "diagram",
    "process",
    "terminal",
    "code",
    "comparison",
    "closing",
]


class Scene(BaseModel):
    id: str

    start: float
    end: float

    type: SceneType

    title: str = ""
    subtitle: str = ""

    visual: str = ""

    keywords: List[str] = Field(default_factory=list)

    emphasis: List[str] = Field(default_factory=list)

    motion: str = "smooth"

    sfx: Optional[str] = None

    accent: str = "cyan"

    narration_summary: str = ""


class VideoPlan(BaseModel):
    title: str

    language: str = "fa"

    width: int = 1080
    height: int = 1920

    duration: float

    scenes: List[Scene]
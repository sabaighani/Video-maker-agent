export type SceneKind =
  | "hook"
  | "kinetic_text"
  | "comparison"
  | "brain_body"
  | "node_graph"
  | "data_flow"
  | "pipeline"
  | "terminal"
  | "browser"
  | "code"
  | "tool_network"
  | "error_success"
  | "entity_reveal"
  | "timeline"
  | "orbit"
  | "split"
  | "transformation"
  | "summary"
  | "outro";

export type CompositionType =
  | "hero_center"
  | "topology"
  | "diagram"
  | "split"
  | "stack"
  | "left_focus"
  | "right_focus"
  | "bottom_focus"
  | "full_canvas"
  | "terminal_focus"
  | "network"
  | "before_after"
  | "character_system"
  | "object_cluster"
  | "camera_closeup"
  | "deep_dive";

export type FocusTarget =
  | "headline"
  | "main_object"
  | "diagram"
  | "terminal"
  | "entity"
  | "connection"
  | "error"
  | "success"
  | "character"
  | "data"
  | "code"
  | "file"
  | "browser"
  | "none";

export type CameraType =
  | "static"
  | "push_in"
  | "pull_out"
  | "pan_left"
  | "pan_right"
  | "pan_up"
  | "pan_down"
  | "orbit"
  | "rack_focus"
  | "follow";

export type ElementType =
  | "text"
  | "node"
  | "line"
  | "circle"
  | "brain"
  | "person"
  | "agent"
  | "model"
  | "terminal"
  | "browser"
  | "file"
  | "code"
  | "logo"
  | "image"
  | "icon"
  | "packet"
  | "status"
  | "panel"
  | "arrow"
  | "group";

export interface VideoElement {
  id: string;
  type: ElementType;
  label: string;
  role: string;
  depth: number;
  emphasis: number;
  entry: string;
}

export interface CameraPlan {
  type: CameraType;
  intensity: number;
  focus_target: string;
}

export interface TransitionPlan {
  type: string;
  continuity: string;
  carry_element: string;
}

export interface VisualLayer {
  name: string;
  purpose: string;
  elements: string[];
}

export interface SfxEvent {
  category:
  | "whoosh"
  | "click"
  | "impact"
  | "digital"
  | "glitch";

  offset: number;
  volume: number;
}

export interface VideoScene {
  id: string;
  start: number;
  end: number;

  kind: SceneKind;

  headline: string;
  kicker: string;
  voice_text: string;

  concept: string;
  visual_reason: string;
  visual_metaphor: string;

  composition: CompositionType;

  focus_target: FocusTarget;
  blur_background: boolean;

  camera: CameraPlan;

  visual_layers: VisualLayer[];
  attention_sequence: string[];
  visual_actions: string[];

  elements: VideoElement[];

  must_show: string[];
  must_not_show: string[];

  motion: string[];

  continuity: string;
  transition: TransitionPlan;

  entities: string[];

  sfx: SfxEvent[];

  accent:
  | "cyan"
  | "orange"
  | "red"
  | "green"
  | "purple"
  | "yellow";

  energy: number;
}

export interface VideoStyle {
  theme: string;
  background: string;
  primary_accent: string;
  secondary_accent: string;
}

export interface CreativeDirection {
  visual_strategy: string;
  story_strategy: string;
  motion_strategy: string;
  composition_strategy: string;
}

export interface VideoAsset {
  id: string;
  query: string;
  kind:
  | "logo"
  | "photo"
  | "illustration";
  usage: string;
}

export interface VideoPlan {
  title: string;
  language: string;
  duration: number;

  style: VideoStyle;

  creative_direction: CreativeDirection;

  scenes: VideoScene[];

  assets: VideoAsset[];
}
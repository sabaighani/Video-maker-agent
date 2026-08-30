import React from "react";


import { HeroScene } from "./scenes/HeroScene";
import { KineticScene } from "./scenes/KineticScene";
import { DiagramScene } from "./scenes/DiagramScene";
import { ProcessScene } from "./scenes/ProcessScene";
import { TerminalScene } from "./scenes/TerminalScene";
import { CodeScene } from "./scenes/CodeScene";
import { ComparisonScene } from "./scenes/ComparisonScene";
import { ClosingScene } from "./scenes/ClosingScene";

export const SceneRenderer: React.FC<{
    scene: any;
    frame: number;
    fps: number;
}> = ({
    scene,
    frame,
    fps,
}) => {

        switch (scene.type) {

            case "hero":
                return (
                    <HeroScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "kinetic":
                return (
                    <KineticScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "diagram":
                return (
                    <DiagramScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "process":
                return (
                    <ProcessScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "terminal":
                return (
                    <TerminalScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "code":
                return (
                    <CodeScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "comparison":
                return (
                    <ComparisonScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            case "closing":
                return (
                    <ClosingScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );

            default:
                return (
                    <HeroScene
                        scene={scene}
                        frame={frame}
                        fps={fps}
                    />
                );
        }
    };
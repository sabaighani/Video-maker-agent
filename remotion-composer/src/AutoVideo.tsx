import React from "react";

import {
    AbsoluteFill,
    Audio,
    Sequence,
    staticFile,
    useVideoConfig,
} from "remotion";

import planJson from "../public/generated/video-plan.json";

import {
    VideoPlan,
} from "./types";

import {
    Background,
    CinematicOverlay,
} from "./components/Background";

import {
    SceneRenderer,
} from "./components/SceneRenderer";

import {
    SfxTrack,
} from "./components/SfxTrack";

import "./style.css";


const plan =
    planJson as VideoPlan;


export const AutoVideo: React.FC =
    () => {

        const {
            fps,
        } = useVideoConfig();

        const scenes =
            Array.isArray(
                plan.scenes,
            )
                ? plan.scenes
                : [];

        const totalFrames =
            Math.max(
                1,
                Math.ceil(
                    Number(
                        plan.duration,
                    ) *
                    fps,
                ),
            );

        return (
            <AbsoluteFill
                className="video-root"
            >
                <Background />

                {/* Voice */}
                <Sequence
                    from={0}
                    durationInFrames={
                        totalFrames
                    }
                >
                    <Audio
                        src={staticFile(
                            "generated/voice.mp3",
                        )}
                        volume={1}
                    />
                </Sequence>

                {/* Scenes */}
                {scenes.map(
                    (
                        scene,
                        index,
                    ) => {

                        const from =
                            Math.max(
                                0,
                                Math.floor(
                                    scene.start *
                                    fps,
                                ),
                            );

                        const frames =
                            Math.max(
                                1,
                                Math.ceil(
                                    (
                                        scene.end -
                                        scene.start
                                    ) *
                                    fps,
                                ),
                            );

                        return (
                            <Sequence
                                key={
                                    scene.id ||
                                    `scene-${index}`
                                }
                                from={
                                    from
                                }
                                durationInFrames={
                                    frames
                                }
                                layout="none"
                            >
                                <SceneRenderer
                                    scene={
                                        scene
                                    }
                                    index={
                                        index
                                    }
                                    previousScene={
                                        index >
                                            0
                                            ? scenes[
                                            index -
                                            1
                                            ]
                                            : undefined
                                    }
                                />
                            </Sequence>
                        );
                    },
                )}

                <SfxTrack
                    plan={
                        plan
                    }
                />

                <CinematicOverlay />
            </AbsoluteFill>
        );
    };
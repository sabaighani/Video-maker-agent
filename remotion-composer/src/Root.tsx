import React from "react";

import {
  Composition,
} from "remotion";

import planJson from "../public/generated/video-plan.json";

import {
  AutoVideo,
} from "./AutoVideo";

import {
  VideoPlan,
} from "./types";


const plan =
  planJson as VideoPlan;


export const RemotionRoot: React.FC =
  () => {

    const fps = 30;

    const durationInFrames =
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
      <Composition
        id="AutoVideo"
        component={
          AutoVideo
        }
        durationInFrames={
          durationInFrames
        }
        fps={fps}
        width={1080}
        height={1920}
        defaultProps={{}}
      />
    );
  };


export const Root =
  RemotionRoot;
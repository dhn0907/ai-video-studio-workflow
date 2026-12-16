import React from 'react';
import { Composition } from 'remotion';
import { EpisodeProps, VideoTemplate } from './VideoTemplate';

const FPS = 30;

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Video-Series"
      component={VideoTemplate}
      calculateMetadata={({ props }) => {
        const p = props as unknown as EpisodeProps;
        return {
          durationInFrames: Math.max(30, Math.ceil((p?.totalDuration || 10) * FPS)),
        };
      }}
      defaultProps={{
        audioFile: '',
        hasBgm: false,
        totalDuration: 10,
        scenes: [],
      }}
      fps={FPS}
      width={1080}
      height={1920}
    />
  );
};

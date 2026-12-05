// Video 7 «El efecto Pigmalión» en el estilo collage (con texturas y fuentes de Envato).
import React from 'react';
import {CollageTrack, Plan} from './Collage';
import plan from './pigmalion.json';
export const PigmalionCollage: React.FC = () => <CollageTrack plan={plan as unknown as Plan} />;
export const pigmalionCollagePlan = plan as unknown as Plan;

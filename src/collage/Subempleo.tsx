// Video 6 «Tienes trabajo… pero estás subempleado» en el estilo collage.
import React from 'react';
import {CollageTrack, Plan} from './Collage';
import plan from './subempleo.json';
export const SubempleoCollage: React.FC = () => <CollageTrack plan={plan as unknown as Plan} />;
export const subempleoCollagePlan = plan as unknown as Plan;

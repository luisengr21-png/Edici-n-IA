// Video 8 «¿Y si te haces rico de golpe?» en el estilo editorial.
import React from 'react';
import {EditorialTrack, Plan} from './Editorial';
import plan from './rico8.json';
export const Rico8: React.FC = () => <EditorialTrack plan={plan as unknown as Plan} />;
export const rico8Plan = plan as unknown as Plan;

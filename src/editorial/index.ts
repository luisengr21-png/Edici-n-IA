// Punto de entrada solo del estilo editorial (videos 8 en adelante): así el render no carga los videos anteriores.
import {registerRoot} from 'remotion';
import {RootEditorial} from './RootEditorial';
registerRoot(RootEditorial);

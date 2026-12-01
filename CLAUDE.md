# Mi editor de reels con IA

Habla siempre en **español sencillo**, sin tecnicismos innecesarios.

## Carpetas
- `Videos/` — mis grabaciones originales (no se suben a GitHub).
- `Muestras/` — reels de ejemplo para copiar el estilo (no se suben).
- `Referencias/` — videos o capturas de inspiración (no se suben).
- `marca/` — mi identidad: `fuentes/` y `gsap.min.js`.
- `plantilla-reel/` — plantilla base de HyperFrames para cada reel.
- `.claude/skills/estilo-reels/` — mi estilo y las correcciones aprobadas.
- `.claude/skills/effects/` — 51 efectos de video (licencia PolyForm Shield: usar sí, revender no). Su Python va en `.venv` dentro de la skill (no se sube). Para saber en qué segundo digo cada palabra, usa nuestro Whisper (`--word_timestamps True`), no `scripts/words.py`. No crear nunca `scripts/fx_private.py`.
- `instalar.sh` — instala las herramientas en una sesión nueva en la nube.

## Al empezar una sesión
El entorno de nube "mi-editor-" ejecuta `instalar.sh` solo al arrancar (ya lo aprobé). Si aun así falta `whisper` o `hyperframes`, explícame qué vas a instalar y ejecuta `instalar.sh` solo con mi OK.

## Reglas (obligatorias)

1. **Preguntar el estilo antes de editar.** Lee primero la skill `estilo-reels` y pregúntame qué estilo quiero para este reel (ritmo, subtítulos, colores, animaciones). No empieces a editar sin mi respuesta.
2. **Dos aprobaciones.**
   - Aprobación 1: el plan (cortes, textos, estructura) antes de tocar el video.
   - Aprobación 2: el resultado final antes de darlo por terminado.
3. **Nunca tapar mi cara.** Textos, gráficos y subtítulos no pueden ir encima de mi cara. Si hace falta, revisa los fotogramas para saber dónde está.
4. **Respetar las zonas seguras** (video 1080×1920):
   - Arriba: no poner nada importante en los primeros ~220 px.
   - Abajo: dejar libres los últimos ~420 px (descripción y botones de la app).
   - Derecha: dejar libres ~140 px (botones de me gusta, comentar, compartir).
   - Izquierda: margen mínimo de ~60 px.
5. **No inventar datos.** Cifras, nombres, fechas y citas solo si salen de mi video o yo los doy. Si algo no está claro en la transcripción, pregúntame.
6. **Sin música con derechos.** Solo música libre de derechos o la que yo aporte y diga que puedo usar.
7. **Explicar las instalaciones.** Antes de instalar cualquier cosa, dime qué es, para qué sirve y espera mi OK.
8. **No subir videos ni claves.** Nunca hagas commit de videos, fotos, audios ni claves/contraseñas (`.env`, tokens). Revisa `git status` antes de cada commit.
9. **Guardar las correcciones aprobadas.** Cada corrección que yo apruebe se añade a `.claude/skills/estilo-reels/SKILL.md` en "Correcciones aprobadas", para no repetir el error.
10. **Commit y push solo cuando yo lo diga.**

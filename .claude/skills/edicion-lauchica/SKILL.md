---
name: edicion-lauchica
description: Estilo de edición "Lau Chica" (@laura_chica20) para sus reels de siempre — pastel, cálido, títulos con serifa y acento fucsia. Cárgala cuando se elija este estilo para editar un video, y guarda aquí cada corrección aprobada.
---

# Estilo Lau Chica · mis reels de siempre

Lee esta skill entera antes de editar con este estilo. No mezcles nada de otros estilos.
Resumen rápido en `estilo.md`. Aspecto aprobado en `muestra-aprobada.html`
(ábrela con `?escena=gancho|lista|frase` y `&guia=1` para ver las zonas seguras).

Reglas de CLAUDE.md que siempre mandan: dos aprobaciones, nunca tapar la cara,
zonas seguras (arriba 0–240, abajo 1340–1920, lados fuera de x 60–1020),
no inventar datos, sin música con derechos.

## A. Quién soy y a quién le hablo
- Temas: emprendimiento y negocio, tecnología e IA, estilo de vida, educación y divulgación.
- Público: general. Explicar sin tecnicismos; si sale un término técnico, que se entienda por contexto.
- Tono: cercano y cálido, como hablar con una amiga. Nada agresivo ni exagerado.

## B. Color
- Paleta pastel:
  - Lavanda `#E8DFF5` · Rosa suave `#FCE1EC` · Melocotón `#FFE5D4` · Menta `#DDF3EA` · Crema `#FFF8F3`
- Acento: fucsia `#E8368F` (palabras resaltadas, números de lista, stickers).
- Texto oscuro: tinta `#2B2233` (nunca negro puro).
- Imagen del video: **cálido suave**. Corregir exposición y balance, luego un toque dorado ligero.
  Piel natural: si la piel se ve naranja, bajar el efecto.

## C. Letras
- Títulos y tarjetas: **Playfair Display** 600 (cursiva 600 para palabras destacadas en fucsia).
- Subtítulos y texto de listas: **Montserrat** Bold 700 (listas en 600).
- Mayúsculas normales: mayúscula solo al inicio y en nombres propios.
- Archivos en `marca/fuentes/`; copiarlos a `assets/fonts/` de cada proyecto.

## D. Subtítulos
- Frases cortas: 3–5 palabras por bloque, máximo 2 líneas.
- Blanco `#FFFFFF` con borde tinta de 12 px (`paint-order: stroke fill`) y sombra suave.
- Tamaño 66 px, interlineado 1.18, centrados, ancho entre x 60 y 1020.
- Resaltar en fucsia 1–3 palabras clave por frase (no más).
- **Se adaptan**: van debajo de la cara (≈ y 1150–1310). Si una tarjeta ocupa la parte baja,
  suben arriba (≈ y 268). Nunca encima de la cara ni en las zonas de la app.
- Transcribir con Whisper (`--word_timestamps True`) y revisar la ortografía. No cambiar lo que digo.

## E. Títulos del gancho
- El texto se decide en cada video: proponer 3 opciones (pregunta, promesa o frase fuerte)
  en la aprobación 1 de cortes y título.
- Recuadro crema `rgba(255,248,243,.86)`, esquinas de 34 px, sombra suave.
- Playfair 600 a 72 px en tinta; 1–2 palabras en cursiva fucsia.
- Arriba, por encima de la cara (empieza en y ≈ 260 y termina antes de la frente).
- Entra **palabra a palabra** (fundido + subida de 14 px por palabra, al ritmo de la voz).
- Se queda **toda la primera frase** y sale con un fundido suave.

## F. Portadas
- Un fotograma del video: cara visible, ojos abiertos, expresión natural.
- Texto: el mismo del gancho, con el estilo del gancho (recuadro crema y Playfair).
- Perfil "parecido": mismos colores y letras; la posición del texto puede variar según la foto.
- El texto, dentro de la zona central para que se lea también en la cuadrícula del perfil (recorte 4:5 y 1:1).

## G. Cortes y ritmo
- Ritmo **natural**: quitar silencios largos (más de ~0,6 s) y errores; dejar respiraciones.
- Muletillas: quitar las obvias (errores, repeticiones, frases empezadas dos veces);
  dejar las que suenen naturales.
- Zooms **suaves** (105–115 %) en frases importantes; nunca más de 2x.
- Disimular saltos de corte con un zoom suave cuando haga falta.

## H. Tarjetas y stickers
- Tipos: **listas numeradas** (los puntos aparecen mientras los nombro; los que faltan, al 28 % de opacidad)
  y **dato o frase clave**.
- Estilo **cristal pastel**: degradado blanco→lavanda translúcido, desenfoque de 26 px,
  borde blanco de 2 px, esquinas de 44 px, sombra suave.
- Títulos de tarjeta en Playfair cursiva; números en círculo fucsia con número blanco.
- Colocación: debajo de la cara (≈ y 895–1320) y entre x 90 y 990. Si choca con un subtítulo, el subtítulo se mueve.
- Stickers: **pocos y pequeños** (1–2 por video), p. ej. la estrella fucsia de la muestra.
  Siempre dentro de los márgenes.
- Datos y cifras en tarjetas: solo lo que digo en el video.

## I. Sonidos, audio y música
- Efectos **sutiles**: pop suave (tarjetas y stickers), whoosh (zooms y transiciones),
  clic (puntos de lista), ding (dato importante). Solo en títulos y tarjetas, no en cada corte.
- Los efectos los **genero yo** con código (ffmpeg/síntesis): 100 % libres de derechos.
- Volumen de los efectos: **bajos**, siempre por debajo de la voz (unos −18 a −22 dB respecto a la voz).
- Voz: **limpiar y nivelar** (quitar ruido de fondo, volumen parejo, aprox. −14 LUFS).
- **Sin música**: la pone Laura en la app al publicar.

## J. Entrega
- Video MP4 H.264, **1080×1920, 30 fps**, audio AAC.
- Además: **portada** (JPG 1080×1920) y **texto del post** (descripción en tono cercano + hashtags).
- Nombres: **fecha + tema**, p. ej. `2026-12-03_trucos-ia.mp4`, `2026-12-03_trucos-ia_portada.jpg`,
  `2026-12-03_trucos-ia_post.txt`.
- Antes de exportar: vista previa completa (aprobación 2).

## Correcciones aprobadas
Cada vez que Laura apruebe una corrección, añádela aquí:
`- AAAA-MM-DD: qué estaba mal → cómo se hace ahora`

- 2026-12-03: el título del gancho tapaba la parte alta de la cabeza → título compacto (72 px) que termina antes de la frente.
- 2026-12-03: un sticker se salía del margen lateral → todo elemento, sticker incluido, entre x 60 y 1020.
- 2026-12-03: una tarjeta se metía en la zona baja de la app → las tarjetas terminan antes de y 1340; si no cabe, se reduce el texto.
- 2026-12-03: un subtítulo pisaba una tarjeta → subtítulos y tarjetas nunca se solapan; se mueve el subtítulo.

## Registro de cambios
- 2026-12-03: skill creada a partir de la entrevista y de las muestras aprobadas (secciones A–J).
  Sustituye a la antigua `edicion-mi-marca`. Referencias de video pendientes de recibir.

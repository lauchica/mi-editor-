---
name: edicion-lauchica
description: Estilo de edición "Lau Chica" (@laura_chica20) para sus reels de siempre — pastel, cálido, títulos con serifa y acento fucsia. Cárgala cuando se elija este estilo para editar un video, y guarda aquí cada corrección aprobada.
---

# Estilo Lau Chica · mis reels de siempre

Lee esta skill entera antes de editar con este estilo. No mezcles nada de otros estilos.
Resumen rápido en `estilo.md`. Aspecto aprobado en `muestra-aprobada.html`
(ábrela con `?escena=gancho|lista|frase|pantalla|cierre` y `&guia=1` para ver las zonas seguras).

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
- **Con un poco más de color**: el video debe verse vivo, no apagado. Ajuste aprobado:
  `eq=contrast=1.05:brightness=0.015:saturation=1.08,vibrance=intensity=0.20` + el toque cálido
  (`colorbalance=rm=0.015:bm=-0.02:rh=0.02:gh=0.005:bh=-0.02`). Probar niveles en fotogramas de cada fondo
  y quedarse con el más alto en el que la piel **no** se ponga naranja.

## C. Letras
- Títulos y tarjetas: **Playfair Display** 600 (cursiva 600 para palabras destacadas en fucsia).
- Subtítulos y texto de listas: **Montserrat** Bold 700 (listas en 600).
- Mayúsculas normales: mayúscula solo al inicio y en nombres propios.
  Excepción: la primera línea del gancho y del cierre va en MAYÚSCULAS (Montserrat 800).
- Archivos en `marca/fuentes/`; copiarlos a `assets/fonts/` de cada proyecto.

## D. Subtítulos
- Frases cortas: 3–5 palabras por bloque, máximo 2 líneas.
- **Discretos**: Montserrat Bold 48 px, interlineado 1.25, blanco, **sin borde**,
  con sombra suave en capas: `0 1px 2px rgba(20,12,24,.7), 0 2px 6px rgba(20,12,24,.55), 0 6px 22px rgba(20,12,24,.45)`.
- Centrados, ancho entre x 60 y 1020.
- Resaltar 1–3 palabras clave por frase en rosa claro `#FF7DBE` (el fucsia oscuro se lee mal sobre video).
- **Se adaptan**: van debajo de la cara (≈ y 1170–1300). Si una tarjeta o un móvil ocupa la parte baja,
  suben arriba (≈ y 268) o van justo debajo del móvil. Nunca encima de la cara ni en las zonas de la app.
- Comprobar la lectura en cada video: si el fondo es muy claro, reforzar la sombra (nunca volver al borde grueso sin preguntar).
- **Fondo rojo o muy fuerte**: nada de fucsia ni rosa. Las palabras resaltadas sobre el video van en
  **dorado claro** `#FFE0B8` (gancho, subtítulos y cierre); se lee claro y combina con luces cálidas.
- Transcribir con Whisper (`--word_timestamps True`) y revisar la ortografía. No cambiar lo que digo.

## E. Títulos del gancho
- El texto se decide en cada video: proponer 3 opciones (pregunta, promesa o frase fuerte)
  en la aprobación 1 de cortes y título.
- **Mezcla de letras sin recuadro**, directamente sobre el video:
  - Línea 1: Montserrat 800, 58 px, MAYÚSCULAS, blanco, espaciado de 3 px (2–3 palabras).
  - Línea 2: Playfair cursiva 600, 92 px, rosa `#FF7DBE` (la idea clave, 2–4 palabras).
  - Sombra: `0 2px 6px rgba(20,12,24,.45), 0 6px 26px rgba(20,12,24,.35)`.
- Cada línea cabe en una sola fila: si una palabra queda sola, repartir de nuevo las palabras o acortar.
- Arriba, por encima de la cara (empieza en y ≈ 262 y termina antes de la frente).
- Entra **palabra a palabra** (fundido + subida de 14 px por palabra, al ritmo de la voz).
- Se queda **toda la primera frase** y sale con un fundido suave.

## F. Portadas
- Un fotograma del video: cara visible, ojos abiertos, expresión natural.
- Texto: el mismo del gancho, con el estilo del gancho (mezcla MAYÚSCULAS + cursiva Playfair, sin recuadro).
- Perfil "parecido": mismos colores y letras; la posición del texto puede variar según la foto.
- El texto, dentro de la zona central para que se lea también en la cuadrícula del perfil (recorte 4:5 y 1:1).

## G. Cortes y ritmo
- Ritmo **natural**: quitar silencios largos (más de ~0,6 s) y errores; dejar respiraciones.
- Muletillas: quitar las obvias (errores, repeticiones, frases empezadas dos veces);
  dejar las que suenen naturales.
- Zooms **suaves** (105–115 %) en frases importantes; nunca más de 2x.
- Disimular saltos de corte con un zoom suave cuando haga falta.
- **Revisar fotograma a fotograma el principio y el final de cada toma**: fuera celular, miradas al móvil,
  risas o gestos que no son del video. Cortar justo cuando termina la voz.
- Comprobar que cada palabra clave se oye de verdad (escuchar el trozo, no fiarse solo de los tiempos de Whisper).
  Si la palabra solo está en una toma con algo que sobra, se puede dejar su audio y poner la imagen de otro momento.
- **Planos de apoyo**: si Laura graba tomas de manos, móvil, tablet u ordenador, alternarlas con su cara
  para que haya un plano nuevo cada **4–6 s**. Nunca inventar planos que no existen; si no hay, usar zooms.

## H. Tarjetas y stickers
- Tipos: **listas numeradas** (los puntos aparecen mientras los nombro; los que faltan, al 28 % de opacidad)
  y **dato o frase clave**.
- Estilo **cristal pastel**: degradado blanco→lavanda translúcido, desenfoque de 26 px,
  borde blanco de 2 px, esquinas de 44 px, sombra suave.
- Títulos de tarjeta en Playfair cursiva; números en círculo fucsia con número blanco.
- **Fondo rojo o muy fuerte**: el acento de las tarjetas (números de lista y palabra destacada) toma
  el color del fondo (p. ej. rojo árbol `#C8161F`), el cristal se hace más blanco
  (`rgba(255,255,255,.72)` → `rgba(232,223,245,.6)`) y el sticker pasa a dorado `#F2C27A`.
- Colocación: debajo de la cara (≈ y 895–1320) y entre x 90 y 990. Si choca con un subtítulo, el subtítulo se mueve.
- Stickers: **pocos y pequeños** (1–2 por video), p. ej. la estrella fucsia de la muestra.
  Siempre dentro de los márgenes.
- Datos y cifras en tarjetas: solo lo que digo en el video.
- **Pantallas en móvil**: las grabaciones de pantalla van dentro de un marco de teléfono
  (450×880 px, esquinas de 64 px, marco `#1D1720` con isla) centrado (≈ y 290–1170),
  sobre el plano de Laura desenfocado (blur 28 px, brillo 88 %). Subtítulo justo debajo del móvil.
- **Cierre**: último plano oscurecido y desenfocado (blur 22 px, brillo 55 %) con la frase final
  en el estilo del gancho (MAYÚSCULAS + cursiva rosa) y `@laura_chica20` en Montserrat 700, 44 px, blanco.
  Va sobre el pecho (≈ y 1000–1300), nunca sobre la cara. Sin logos de redes sociales.

## I. Sonidos, audio y música
- Efectos **sutiles**: pop suave (tarjetas y stickers), whoosh (zooms y transiciones),
  clic (puntos de lista), ding (dato importante). Solo en títulos y tarjetas, no en cada corte.
- Los efectos los **genero yo** con código (ffmpeg/síntesis): 100 % libres de derechos.
- Volumen de los efectos: **bajos**, siempre por debajo de la voz (unos −18 a −22 dB respecto a la voz).
- Voz: **limpiar y nivelar** (quitar ruido de fondo, volumen parejo, aprox. −14 LUFS).
- **Emparejar las tomas antes de nivelar**: medir cada toma (volumen y agudos) e igualarlas
  (misma sonoridad, ±1 dB; suavizar con EQ la toma que suene más dura), luego un compresor suave y el −14 LUFS final.
- **Sin música**: la pone Laura en la app al publicar.

## J. Entrega
- Video MP4 H.264, **1080×1920, 30 fps**, audio AAC.
- Además: **portada** (JPG 1080×1920) y **texto del post** (descripción en tono cercano + hashtags).
- Nombres: **fecha + tema**, p. ej. `2026-12-03_trucos-ia.mp4`, `2026-12-03_trucos-ia_portada.jpg`,
  `2026-12-03_trucos-ia_post.txt`.
- Antes de exportar: vista previa completa (aprobación 2).

## K. Producto / UGC (solo videos de producto, belleza o UGC)
Módulo aparte: en los reels normales se siguen usando las tarjetas de cristal y los subtítulos discretos.
Muestra aprobada en `muestra-ugc.html`. Inspirado en la forma de diseñar de una referencia UGC
(nunca copiar sus textos, marca, música ni caras).
- Color extra: **amarillo mantequilla** `#FFF4B8` para los recuadros (alternar con rosa suave `#FCE1EC`).
  Texto en fucsia `#E8368F`; tinta `#2B2233` solo dentro del buscador.
- Letra: **Montserrat 800** (texto de recuadros) y **Playfair cursiva 600** (título de producto).
- 5 tipos de texto:
  1. **Etiqueta**: Montserrat 800, 66 px, fucsia sobre recuadro mantequilla (esquinas 6 px, relleno 22/30 px,
     sombra suave). Entra barriendo de izquierda a derecha (~0,35 s) y una estrella fucsia gira debajo.
  2. **Buscador**: barra blanca con borde fucsia de 3 px, esquinas redondas, cursor fucsia y círculo ✕ fucsia.
     Montserrat 600, 44 px, tinta. El texto se escribe letra a letra con cursor que parpadea.
  3. **Texto tecleado**: 1–2 líneas en recuadros mantequilla (Montserrat 800, 60 px, fucsia) que aparecen
     letra a letra (~0,06 s por letra); la última termina en «_».
  4. **Lista**: cajitas mantequilla/rosa (Montserrat 800, 48 px) en fila, entran una a una (~0,5 s entre ellas)
     subiendo con un giro de ±2°, como stickers. Si no caben en una fila, se acortan las palabras.
  5. **Título de producto**: Playfair cursiva 600, 96 px, crema `#FFF8F3`, brillo rosa
     (`0 0 18px rgba(232,54,143,.55)` + sombra suave) y 2–3 chispas fucsia/mantequilla que titilan.
- Colocación: igual que las tarjetas (debajo de la cara, antes de y 1340, entre x 60 y 1020) o arriba (≈ y 262)
  si no hay sitio. Un solo texto a la vez; sale con fundido corto antes del siguiente.
- Datos del producto: solo lo que se dice o se muestra en el video.

## L. Carruseles (4:5, 1080×1350)
- **Portada con pregunta que rete**: lámina 1 con foto completa y sombreado del color del carrusel.
  - Línea 1: la pregunta en MAYÚSCULAS (letra de cuerpo del carrusel, peso fuerte, blanco).
  - Línea 2: el final de la pregunta en cursiva grande, en el color de acento del carrusel.
  - Debajo, el tema del carrusel en una **cajita pequeña** (píldora translúcida, MAYÚSCULAS ~21 px,
    borde blanco fino), siempre en una sola línea.
  - La pregunta es directa y personal («¿Y si no eres tú la que manda en tu dinero?»), sin inventar datos.
- La descripción del post empieza con la misma pregunta.
- Texto sobre el pecho o la parte baja, nunca sobre la cara; cada línea cabe en una fila.

## Correcciones aprobadas
Cada vez que Laura apruebe una corrección, añádela aquí:
`- AAAA-MM-DD: qué estaba mal → cómo se hace ahora`

- 2026-12-03: el título del gancho tapaba la parte alta de la cabeza → el gancho termina siempre antes de la frente; si no cabe, se reduce o se acorta.
- 2026-12-03: un sticker se salía del margen lateral → todo elemento, sticker incluido, entre x 60 y 1020.
- 2026-12-03: una tarjeta se metía en la zona baja de la app → las tarjetas terminan antes de y 1340; si no cabe, se reduce el texto.
- 2026-12-03: un subtítulo pisaba una tarjeta → subtítulos y tarjetas nunca se solapan; se mueve el subtítulo.
- 2026-12-03: en el gancho una palabra quedaba sola en una línea («USO») → cada línea del gancho cabe en una fila; se reparten las palabras.
- 2026-12-03: los subtítulos discretos se leían peor sobre fondo claro → sombra en tres capas y comprobación en cada video.
- 2026-12-03 (reel 1202): el fucsia no combinaba con un fondo rojo → con fondo rojo o muy fuerte, resaltados en dorado claro sobre video y acento de tarjetas (números, palabra destacada) en el color del fondo.
- 2026-12-03 (reel 1202): quedaban fotogramas mirando el celular al final de tomas → revisar inicio y final de cada toma y cortar donde termina la voz.
- 2026-12-03 (reel 1202): «Quédate» no se oía (el corte cayó en una risa) → comprobar escuchando que cada palabra clave suena; solo la palabra, sin risas ni ruidos.
- 2026-12-03 (reel 1202): una toma sonaba dura y otra suave → emparejar volumen y tono de cada toma antes de nivelar.
- 2026-12-03 (reel 1202): el video se veía apagado → más color (saturación 1.08 + vibrance 0.20, contraste 1.05), siempre con la piel natural.

## Registro de cambios
- 2026-12-03: skill creada a partir de la entrevista y de las muestras aprobadas (secciones A–J).
  Sustituye a la antigua `edicion-mi-marca`. Referencias de video pendientes de recibir.
- 2026-12-03: ajustes tras estudiar 3 referencias (solo la forma de editar) y aprobar las muestras v2:
  gancho con mezcla de letras sin recuadro, subtítulos discretos, planos de apoyo cada 4–6 s,
  pantallas dentro de un móvil y cierre con @laura_chica20. Color e imagen sin cambios (cálido suave).
- 2026-12-03: correcciones del reel 1202: colores para fondos rojos/fuertes (D, H), revisión de inicio y final
  de toma y de palabras clave (G), y voz emparejada por toma (I).
- 2026-12-03: imagen con un poco más de color (B), aprobada en el reel 1202.
- 2026-12-19: nuevo módulo Producto/UGC (K): amarillo mantequilla, etiqueta, buscador, texto tecleado,
  lista de stickers y título de producto, con muestra `muestra-ugc.html`. Los reels normales no cambian.
- 2026-12-19: nueva sección Carruseles (L): portada con pregunta que rete y el tema en una cajita pequeña,
  aprobada en los 6 carruseles del 19 de diciembre.

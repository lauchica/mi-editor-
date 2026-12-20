---
name: edicion-luisospina
description: Estilo de edición "Luis Ospina" (@luis_ospina363) — más masculino, azul marino y naranja, letras Inter/Poppins, cajas sólidas e imagen fría con contraste. Cárgala cuando se elija este estilo para editar un video, y guarda aquí cada corrección aprobada.
---

# Estilo Luis Ospina

Lee esta skill entera antes de editar con este estilo. **No mezcles nada del estilo Lau Chica**
(ni pastel, ni fucsia/rosa, ni Playfair, ni cristal claro).
Resumen rápido en `estilo.md`. Aspecto aprobado en `muestra-aprobada.html`
(ábrela con `?escena=gancho|lista|dato|cierre` y `&guia=1` para ver las zonas seguras).

Reglas de CLAUDE.md que siempre mandan: dos aprobaciones, nunca tapar la cara,
zonas seguras (arriba 0–240, abajo 1340–1920, lados fuera de x 60–1020),
no inventar datos, sin música con derechos.

## A. Quién es y a quién le habla
- Mismo público que Lau Chica: público general. Temas: emprendimiento, negocio, finanzas, tecnología, educación.
- Explicar sin tecnicismos.
- Tono visual **más masculino**: directo, sobrio y seguro. Nada recargado, sin stickers decorativos.

## B. Color
- Paleta:
  - Azul marino `#0F1B2D` (cajas y tarjetas) · Marino claro `#1B2B45` · Naranja `#FF7A1A` (acento)
  - Blanco hielo `#F4F6FA` (texto en tarjetas) · Gris `#9AA6B8` (texto secundario)
- El naranja solo para lo importante: palabra clave, números, rayas y bordes.
- Imagen del video: **fría y con contraste** (negros profundos, tono algo azulado). Ajuste aprobado:
  `eq=contrast=1.12:brightness=-0.012:saturation=0.96,colorbalance=rs=-0.03:gs=-0.005:bs=0.045:rm=-0.015:bm=0.02:rh=0.01:bh=-0.005,curves=master='0/0 0.12/0.08 0.5/0.5 1/1'`
- Piel siempre natural: si se ve gris o azulada, bajar el efecto. Probar en fotogramas de cada fondo.

## C. Letras
- Títulos, gancho, cierre y datos: **Poppins** 800.
- Subtítulos: **Inter** 700. Texto de listas: Inter 600. Texto secundario: Inter 600.
- Gancho y cierre en MAYÚSCULAS. El resto, mayúsculas normales (inicio de frase y nombres propios).
- Archivos en `marca/fuentes/`; copiarlos a `assets/fonts/` de cada proyecto.

## D. Subtítulos
- **Frases cortas**: 3–5 palabras por bloque, máximo 2 líneas.
- Inter 700, 50 px, interlineado 1.22, blanco, centrados entre x 60 y 1020.
- Sombra marcada: `0 0 2px rgba(5,10,20,.9), 0 2px 4px rgba(5,10,20,.8), 0 4px 18px rgba(5,10,20,.55)`.
- 1–3 palabras clave por frase en naranja `#FF7A1A`.
- **Se adaptan**: debajo de la cara (≈ y 1170–1300). Si una tarjeta ocupa la parte baja, suben arriba (≈ y 268).
  Nunca encima de la cara ni en las zonas de la app. Subtítulos y tarjetas nunca se solapan.
- Transcribir con Whisper (`--word_timestamps True`), revisar la ortografía y no cambiar lo que dice.

## E. Gancho
- El texto se decide en cada video: proponer 3 opciones (pregunta, promesa o frase fuerte) en la aprobación 1.
- **Caja sólida** azul marino `#0F1B2D`, esquinas de 14 px, relleno 22/34/24 px, sombra `0 14px 40px rgba(5,10,20,.45)`.
- Poppins 800, 60 px, MAYÚSCULAS, blanco; la idea clave en naranja. Debajo, raya naranja de 90×6 px.
- 1–2 líneas; cada línea cabe en una fila y la caja queda entre x 60 y 1020.
- Posición: donde no tape la cara — arriba (empieza en y ≈ 262 y termina antes de la frente) o debajo de la barbilla.
- Entra **de golpe**: escala 1,08 → 1 y fundido en 0,2 s, con un golpe seco. Se queda toda la primera frase.

## F. Portadas
- Un fotograma del video: cara visible, ojos abiertos, expresión natural.
- Texto: el del gancho, con la misma caja azul marino y naranja.
- Texto dentro de la zona central para que se lea en la cuadrícula del perfil (recortes 4:5 y 1:1).

## G. Cortes y ritmo
- Ritmo **natural**: quitar silencios largos (más de ~0,6 s) y errores; dejar respiraciones.
- Muletillas: quitar las obvias (errores, repeticiones, frases empezadas dos veces).
- Zooms **suaves** (105–115 %) en frases importantes; disimular saltos de corte con un zoom suave.
- Planos de apoyo cada 4–6 s si existen; nunca inventarlos.
- Revisar fotograma a fotograma el principio y el final de cada toma: fuera celular, miradas al móvil,
  risas o gestos que no son del video. Cortar justo cuando termina la voz.
- Comprobar escuchando que cada palabra clave suena de verdad (no fiarse solo de los tiempos de Whisper).

## H. Tarjetas
- Tipos: **listas numeradas** (los puntos se encienden mientras los nombra; los que faltan al 35 %) y **dato**.
- **Sólidas azul marino** `#0F1B2D`, esquinas de 16 px, borde superior naranja de 6 px,
  sombra `0 20px 50px rgba(5,10,20,.45)`, texto blanco hielo.
- Números: cuadrado naranja de 56 px (esquinas 8 px) con el número en Poppins 800 azul marino.
- Lista: Inter 600, 40 px. Título de lista (opcional) Poppins 800, 46 px; si no cabe, se quita.
- Dato: Poppins 800, 64 px (clave en naranja) + línea secundaria Inter 600, 34 px, gris.
- Colocación: debajo de la barbilla, entre x 90 y 990, y **terminan antes de y 1340**.
  Si choca con un subtítulo, el subtítulo se mueve.
- Datos y cifras: solo lo que dice en el video. Sin stickers decorativos.
- **Pantallas en móvil**: marco de teléfono 450×880 px, esquinas 64 px, marco `#0F1B2D`, centrado (≈ y 290–1170),
  sobre el plano desenfocado (blur 28 px, brillo 80 %). Subtítulo justo debajo.
- **Cierre**: último plano desenfocado y oscurecido (blur 16 px, brillo 42 %, saturación 80 %),
  frase final en la caja del gancho y `@luis_ospina363` en Inter 700, 44 px, blanco, debajo (≈ y 960–1260).
  Nunca sobre la cara. Sin logos de redes sociales.

## I. Sonidos, audio y música
- Efectos **secos y marcados**, generados con código (100 % libres de derechos):
  golpe grave/impacto (gancho y tarjetas), clic seco (puntos de lista), whoosh (zooms y transiciones).
  Solo en títulos, tarjetas y zooms, no en cada corte.
- Volumen: más presentes que en Lau Chica pero siempre por debajo de la voz (−14 a −18 dB respecto a la voz).
- Voz: limpiar ruido, **emparejar cada toma** (volumen ±1 dB y tono) y nivelar a ≈ −14 LUFS.
- **Ruido de fondo de la voz** (audios de WhatsApp o grabados en casa): quitarlo con un perfil tomado
  de los silencios del propio audio: `python3 -I limpiar_ruido.py entrada salida.wav "0-0.28,10.85-12.1" 20`
  (tramos en segundos donde no se habla; 20 = dB de reducción). Va antes de la ecualización y la compresión.
  Comprobar con Whisper que todas las palabras se siguen entendiendo.
- **Sin música con derechos**: la música de verdad se pone en la app al publicar.
- **Base de fondo generada** (cuando el video queda muy en silencio, p. ej. videos animados solo con voz):
  `python3 -I fondo_alegre.py fondo.wav DURACION` → base alegre tipo explicativa (tono mayor, marimba, palmas).
  Nunca triste ni en tono menor. Mezcla a ≈ −27 LUFS y que baje cuando hay voz
  (`sidechaincompress=threshold=0.05:ratio=2.5:attack=20:release=300`). Entrada y salida suaves.

## J. Entrega
- Video MP4 H.264, **1080×1920, 30 fps**, audio AAC.
- Además: **portada** (JPG 1080×1920) y **texto del post** (descripción directa y cercana + hashtags).
- Nombres: fecha + tema, p. ej. `2026-12-04_tema.mp4`, `_portada.jpg`, `_post.txt`.
- Antes de exportar: vista previa completa (aprobación 2).

## Correcciones aprobadas
Cada vez que se apruebe una corrección, añádela aquí:
`- AAAA-MM-DD: qué estaba mal → cómo se hace ahora`

- 2026-12-04: en las muestras, las tarjetas tapaban la barbilla → las tarjetas empiezan debajo de la barbilla; si no caben antes de y 1340, se quita el título de la lista.
- 2026-12-07: en un video animado, una tarjeta tapaba a medias otras notas y se veían trozos por detrás → si una tarjeta o caja tapa otros elementos, esos elementos se desvanecen (fundido + bajada corta, ~0,35 s) justo antes de que entre la tarjeta.

## Registro de cambios
- 2026-12-04: skill creada a partir de la entrevista y de las muestras aprobadas (secciones A–J).
  Estilo independiente de Lau Chica: azul marino + naranja, Inter/Poppins, cajas sólidas, imagen fría con contraste.
- 2026-12-07: nueva corrección aprobada: los elementos tapados por una tarjeta se desvanecen antes de que entre.
- 2026-12-20: voz sin ruido de fondo con perfil de los silencios (`limpiar_ruido.py`) y base musical alegre generada
  con código para videos que quedan en silencio (`fondo_alegre.py`), aprobadas en «La rueda del dinero».

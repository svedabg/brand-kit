# Guía de uso de la marca Sveda

## 1. El logo

El símbolo es una **С-bocadillo**: la С de Сведа dibujada como un bocadillo de chat, con un ojo y un guiño.
- En cirílico la С es una S, y en griego también (sigma lunada, Ϲ).
- En latín se lee como un bocadillo con cara.
- Por eso **nunca se usa como primera letra de «Sveda»**: el símbolo va siempre al lado del nombre, no dentro.

| Pieza | Archivo |
|---|---|
| Símbolo | `logo/svg/simbolo-*.svg` |
| Logotipo horizontal (el principal) | `logo/svg/sveda-latin-horizontal-*.svg` |
| Logotipo vertical | `logo/svg/sveda-latin-vertical-*.svg` |
| Logotipo en cirílico | `logo/svg/sveda-cirilico-horizontal-*.svg` |
| Logotipo en griego | `logo/svg/sveda-griego-horizontal-*.svg` (ver punto 4) |
| Icono de app y foto de perfil | `icono/`: **principales `app-tinta` y `app-blanco`** (y sus `avatar-*`); `coral` solo para el bot de avisos y el admin. Favicon de pestaña: `favicon-coral` en todas las webs (y el admin) |
| Favicon | `icono/favicon.svg`, `icono/png/favicon-*.png` |

Todo está en SVG (vector, para cualquier tamaño) y en PNG con fondo transparente.

## 2. Versiones de color

| Versión | Cuándo |
|---|---|
| `positivo` | Sobre fondos claros (papel, blanco). Cuerpo en tinta y guiño en coral. **La principal.** |
| `negativo` | Sobre tinta u otros fondos oscuros. Cuerpo en papel y guiño en coral. |
| `blanco` | Sobre coral o sobre fotos. Todo en blanco, guiño incluido. |
| `tinta` | Una sola tinta: sellos, fax, grabado, impresión barata. |

**Regla del guiño:** sobre coral, todo el logo en blanco. Sobre fondo claro u oscuro, el guiño en coral. Nunca un guiño en tinta sobre coral: destaca demasiado.

## 3. Espacio y tamaño

- **Espacio libre** alrededor del logo: como mínimo, la mitad del ancho del bocadillo. Ahí no entra ningún texto ni otro logo.
- **Tamaño mínimo:**
  - Símbolo: 16 px en pantalla y 5 mm impreso.
  - Logotipo horizontal: 96 px de ancho y 25 mm impreso.

## 4. Cómo se escribe el nombre

| Escritura | Cuándo |
|---|---|
| **Sveda** | Por defecto, en todo lo internacional: web, app, redes, documentos. |
| **Сведа** | Cuando nos dirigimos a Bulgaria en búlgaro. |
| **Σβέντα** | Propuesta para griego: la «д» búlgara suele escribirse «ντ». **Pendiente de confirmar con un nativo** antes de usarla en público. |

Se escribe con mayúscula inicial y el resto en minúsculas. Nunca SVEDA, salvo que lo pida el formato.

## 5. Color

Paleta completa con HEX, RGB y CMYK en [`color/`](color/README.md).

| Color | HEX | Uso |
|---|---|---|
| Tinta | `#1F2B36` | Texto y fondos oscuros |
| Papel | `#F4F1EA` | Fondo de web y documentos |
| Coral | `#FF5A36` | Solo detalles: guiño, focos, marcas pequeñas |
| Blanco | `#FFFFFF` | Logo sobre coral y sobre tinta |
| Melocotón | `#FFC9B5` | Fondos suaves e ilustración |

Reparto:
- **Tinta, papel y blanco** llevan la marca: iconos, botones, fondos y texto.
- **Coral** solo en detalles pequeños: el guiño, el foco de un campo, una marca de estado. Nunca en botones grandes, fondos ni textos largos.
- Iconos principales: **tinta** (cuerpo papel, guiño coral) y **blanco** (cuerpo tinta, guiño coral). El icono coral se reserva para el bot de avisos y el favicon de las webs. El favicon de pestaña de todas las webs es `favicon-coral` (`favicon-tinta` queda como alternativa); lleva el símbolo grande, casi sin margen, para que se lea a 16 px.

## 6. Tipografía

**M PLUS Rounded 1c**, con licencia libre SIL OFL 1.1.
- Tiene terminaciones redondas, como el trazo del logo.
- Cubre todos los idiomas de Sveda: latín con diacríticos (esloveno, serbio y croata latino: č š ž đ ć), cirílico (búlgaro, serbio, ruso, ucraniano) y griego.
- Archivos y licencia en [`tipografia/`](tipografia/README.md).

| Peso | Uso |
|---|---|
| Bold (700) | Títulos y el nombre del logo |
| Medium (500) | Botones y destacados |
| Regular (400) | Texto |

En la web de Sveda la fuente se aloja en el propio servidor, sin Google Fonts. Respaldo: `system-ui, sans-serif`.

El nombre del logo **no se escribe con la fuente**: usa siempre los SVG, porque ya están convertidos a vector y bien espaciados.

## 7. Lo que no se hace

- Estirar, girar, inclinar o poner sombras al logo.
- Cambiar los colores fuera de las cuatro versiones.
- Poner el guiño en tinta sobre coral.
- Usar el símbolo como letra dentro de «Sveda».
- Poner el logo sobre fondos con poco contraste, como coral sobre melocotón.
- Redibujar el nombre con otra letra.

## 8. Regenerar el kit

Todo sale de [`tools/build.py`](tools/build.py), a partir de la geometría del símbolo y de M PLUS Rounded 1c:

```
pip install fonttools   # y tener hb-shape (harfbuzz) y rsvg-convert (librsvg)
python3 tools/build.py
```

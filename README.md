# Jany Micale · 6007 Gene Ave N

[**Descargar el recorrido completo**](https://github.com/djavello/jany-micale-real-estate/releases/download/v1.0.0/Jany_Micale_6007_Gene_Ave_Final.mp4) · [Versión 1.0.0](https://github.com/djavello/jany-micale-real-estate/releases/tag/v1.0.0) · [Subtítulos en español](Jany_Micale_6007_Gene_Ave_Final.srt)

<a href="https://github.com/djavello/jany-micale-real-estate/releases/tag/v1.0.0"><img src="docs/portada.jpg" width="230" align="right" alt="Jany presenta la propiedad en Lehigh Acres"></a>

Recorrido inmobiliario vertical en Lehigh Acres, Florida. El video combina siete intervenciones de Jany Micale, recorridos interiores, exteriores y vuelos de dron. La voz original marca las entradas de texto.

| Entrega | Especificación |
|---|---|
| Imagen | 1080 × 1920 · 30 fps · H.264 |
| Duración | 1 min 51,27 s · 3338 fotogramas |
| Montaje | 15 escenas · 35 clips |
| Audio | AAC estéreo · 48 kHz |
| Subtítulos | 27 bloques · español |

## Explorar

- [Mapa de escenas y tiempos](docs/ESCENAS.md)
- [Restauración, edición y exportación](docs/PRODUCCION.md)
- [Mejoras para la siguiente versión](docs/MEJORAS.md)
- [Permisos y créditos](docs/DERECHOS.md)

<br clear="right">

## Uso público

La versión publicada incluye el MP4 de aproximadamente 298 MB y el SRT. Para examinar el montaje, abre [Tour.jsx](Tour.jsx) y [montaje_final.json](montaje_final.json). Con Node.js 22 puedes comprobar la estructura sin descargar videos ni instalar dependencias.

```sh
git clone https://github.com/djavello/jany-micale-real-estate.git
cd jany-micale-real-estate
npm test
```

## Edición con acceso a los medios

Los originales, las máscaras y los clips de edición tienen acceso restringido. El equipo autorizado puede abrir el montaje con GitHub CLI autenticado, Python 3.12 y Node.js con npm.

```sh
python scripts/restaurar.py montaje
npm install
npm run verificar
npm run studio
```

Selecciona **JanyMicale** en Remotion Studio. Para exportar una copia a `out/recorrido.mp4`, ejecuta `npm run render`. La carpeta de recursos local de Remotion se llama `public/` y está excluida de Git.

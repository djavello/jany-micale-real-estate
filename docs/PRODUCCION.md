# Guía de producción

## Recuperar una versión

El video aprobado se descarga desde [Releases](https://github.com/djavello/jany-micale-real-estate/releases/tag/v1.0.0). Compara su SHA-256 con [SHA256SUMS.txt](../SHA256SUMS.txt) mediante `Get-FileHash -Algorithm SHA256 ruta-al-video.mp4`. Los archivos de edición requieren acceso al almacén privado de medios. La cuenta autenticada en GitHub CLI debe tener permiso de lectura.

Trabaja en una carpeta nueva, preferiblemente en una unidad con al menos 12 GB libres si vas a recuperar todos los paquetes. Desde la raíz ejecuta `python scripts/restaurar.py montaje`. El programa comprueba las sumas de los ZIP y se detiene si un archivo local con el mismo nombre contiene cambios. Con copias locales puedes añadir `--local D:/paquetes` si la carpeta incluye PAQUETES.txt. Los paquetes son independientes.

| Grupo | Contenido | Uso |
|---|---|---|
| montaje | 35 MP4 y mezcla estéreo final | Abrir Tour.jsx y volver a exportar |
| escenas | Fotogramas, siete tomas, máscaras, audio de referencia, cierre y puente aéreo | Editar texto y composición |
| produccion | Voces procesadas, música y referencias | Trabajar la mezcla o revisar el diseño |
| originales | 54 grabaciones de cámara y dron | Volver a seleccionar y recortar planos |
| muestras | Las siete intervenciones aprobadas | Comparar con cambios nuevos |
| todo | Todos los grupos | Recuperación integral |

## Cambiar una escena

1. Crea una rama y conserva la etiqueta v1.0.0 como referencia. Restaura los grupos montaje y escenas. Ejecuta `npm install` una vez.
2. Abre, por ejemplo, `npx remotion studio Ubicacion.jsx`. Los tiempos se expresan en fotogramas a 30 fps. Las posiciones se miden desde la esquina superior izquierda en un lienzo de 1080 × 1920. Comprueba que la máscara coincida con el cabello y que los textos se lean en un teléfono.
3. Exporta una variante con `npx remotion render Ubicacion.jsx Ubicacion public/tour/voz5_revision.mp4 --muted --concurrency=1 --crf=15`. Apunta el campo src de la escena 9 a `tour/voz5_revision.mp4`. Mantén la misma duración para conservar la sincronización.
4. Actualiza los SRT y las marcas si cambias el diálogo. Ejecuta `npm run verificar`, revisa `npm run studio` y exporta con `npm run render`. El montaje usa una sola pista de audio y silencia los clips individuales.

## Reconstrucción técnica

La ruta de Remotion anterior reutiliza los cortes terminados. La ruta original de producción utiliza Python 3.12, PowerShell 7, Windows x64 y FFmpeg incluido en el compositor de Remotion. Para trabajar desde los materiales fuente instala en un entorno virtual las versiones de `requirements.txt`. Los modelos locales de análisis se distribuyen por separado. El reconocimiento usa faster-whisper-small en la carpeta whisper y la segmentación MODNet en modnet.onnx. Las máscaras y los tiempos ya preparados permiten omitir esos modelos al editar la versión aprobada.

- **Voz.** voces.py extrae los canales y las marcas de Whisper. cortes.py aplica los recortes individuales definidos en cortes.json y en su lista takes. Las decisiones de guion prevalecen sobre whisper.json. Los scripts Audio y Mask preparan las composiciones. mix1.py prepara la apertura y Aereo6.py la inserción de dron en Terreno.jsx.
- **Movimiento.** Montaje.py procesa los originales según trim, una fracción del clip. Los perfiles in, out y both concentran la aceleración en los extremos. slow distribuye uniformemente las muestras. Las entradas en Finaliza.py completan y ajustan esa selección. El índice numérico depende del orden de los nombres de archivo. Conserva los 54 nombres y comprueba el campo original antes de sustituir material.
- **Sonido.** Finaliza.py mix recompone la pista de 110 BPM, repite ocho compases, atenúa la música bajo la voz y desplaza los subtítulos a tiempo global. Regenera montaje_final.json, así que guarda aparte cualquier ajuste manual antes de usar esta ruta.
- **Exportación.** Con todo restaurado y las intervenciones aprobadas en public/tour, ejecuta `pwsh -File Exportar.ps1` en una copia limpia sin el archivo final en la raíz. Reutiliza clips existentes por duración. Cambia de nombre los derivados modificados si quieres forzar su regeneración. El proceso normaliza los clips, genera la lista de concatenación y usa FFmpeg para el MP4. Control.py final decodifica el resultado y comprueba su temporización. Esta ruta está configurada para los 3338 fotogramas aprobados.

## Control antes de publicar

Compara la nueva versión con los siete cortes aprobados. Revisa manos, cabello, verticales, continuidad de luz, legibilidad de «casi» y «más de», niveles de voz, cortes de música y datos de contacto. Si cambias duración o estructura, adapta las pruebas de referencia. Las exportaciones y los informes de análisis deben permanecer fuera del historial de Git.

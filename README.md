# Aura Media — prototipo de escritorio

Aplicación de escritorio para Windows 10/11 de 64 bits, creada con Python y PySide6.

## Incluye en esta primera versión

- Interfaz moderna con tema oscuro y claro.
- Diseño adaptable al tamaño de la pantalla y restauración del tamaño/posición de la ventana.
- Reproductor de audio y video con pausa, avance, retroceso, volumen y control de posición.
- Biblioteca multimedia por carpetas.
- Galería visual de imágenes y videos.
- Búsqueda por nombre y filtros de tipo de archivo.
- Recuerda las carpetas añadidas y vuelve a indexarlas al iniciar.
- Permite abrir un archivo desde el Explorador de Windows cuando se asocia el tipo de archivo con la aplicación.

## Ejecutar desde el código en Windows

1. Instala Python 3.12 de 64 bits.
2. Abre la carpeta del proyecto.
3. Ejecuta `build_windows.bat` para crear el entorno e instalar dependencias; o ejecuta manualmente:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```

## Generar el EXE

### Desde un PC Windows

Ejecuta `build_windows.bat`. El archivo generado estará en `dist\AuraMedia.exe`.

### Desde Google Colab

Colab usa Linux. PyInstaller no es un compilador cruzado, por lo que ejecutar PyInstaller en Colab produce un binario Linux, no un `.exe` de Windows. Para obtener el `.exe` sin tener que compilar en tu PC:

1. Descarga y descomprime este proyecto.
2. Sube los archivos a un repositorio de GitHub (debe quedar `app.py`, `requirements.txt` y la carpeta `.github` en la raíz).
3. Abre la pestaña **Actions** del repositorio.
4. Selecciona **Build Aura Media for Windows x64** y pulsa **Run workflow**; también se inicia al hacer push a `main`.
5. Cuando termine, abre la ejecución y descarga el artefacto **AuraMedia-Windows-x64**. Dentro estará `AuraMedia.exe`.

El flujo de GitHub Actions compila en un runner Windows x64. Colab puede utilizarse para editar el código, preparar archivos o empaquetar el proyecto, pero no para ejecutar directamente esa compilación Windows con PyInstaller.

## Nota sobre formatos

La reproducción depende de los códecs y del backend multimedia disponibles para Qt en el equipo. Este prototipo cubre los formatos habituales, pero no promete todavía la compatibilidad prácticamente universal de VLC. Para una segunda versión con compatibilidad ampliada se puede integrar libVLC y distribuir sus bibliotecas y plugins junto al programa.

## Próximas mejoras recomendadas

- Miniaturas reales para videos y extracción de carátulas de audio.
- Listas de reproducción guardables, aleatorias y repetición.
- Subtítulos, pistas de audio y selector de relación de aspecto.
- Atajos de teclado y controles multimedia globales.
- Instalador `.msi` o `.exe`, accesos directos y asociación de formatos.
- Indexación en segundo plano para bibliotecas grandes.
- Reproducción de DVD, red y URLs; soporte ampliado de códecs con libVLC.

## Licencias

PySide6/Qt for Python se distribuye bajo los términos de licencia aplicables de Qt (incluidas opciones LGPL/GPL y comercial). Revisa las obligaciones de licencia de Qt y de cada dependencia antes de redistribuir comercialmente la aplicación.

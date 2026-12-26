# Guía corta: Colab + GitHub Actions para obtener AuraMedia.exe

**No ejecutes PyInstaller en Colab esperando un `.exe`: Colab trabaja sobre Linux y PyInstaller genera binarios para el sistema donde se ejecuta.**

La carpeta `.github/workflows/windows-build.yml` de este proyecto es la parte que compila el ejecutable usando un entorno Windows x64.

1. Entra en GitHub y crea un repositorio vacío llamado `AuraMedia`.
2. Sube el contenido de esta carpeta al nivel raíz del repositorio.
3. En GitHub abre **Actions**.
4. Selecciona **Build Aura Media for Windows x64** y pulsa **Run workflow**.
5. Descarga el artefacto `AuraMedia-Windows-x64` cuando termine.

También puedes usar Google Colab para modificar `app.py`, pero después debes subir los cambios al repositorio para que el runner Windows genere el ejecutable.

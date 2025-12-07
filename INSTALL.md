# Instalación de InstantGIF

## Requisitos Previos

- **Python 3.8 o superior**
- **Windows 10/11** (actualmente solo Windows)
- **Permisos de administrador** (para hotkeys globales)

## Instalación Paso a Paso

### 1. Verificar Python

Abre PowerShell o CMD y ejecuta:

```bash
python --version
```

Deberías ver algo como `Python 3.8.x` o superior.

Si no tienes Python instalado:
- Descarga desde [python.org](https://www.python.org/downloads/)
- Durante la instalación, marca **"Add Python to PATH"**

### 2. Descargar InstantGIF

**Opción A: Clonar con Git**
```bash
git clone https://github.com/tuusuario/InstantGIF.git
cd InstantGIF
```

**Opción B: Descargar ZIP**
1. Descarga el ZIP desde GitHub
2. Extrae en una carpeta
3. Abre PowerShell en esa carpeta

### 3. Crear Entorno Virtual (Recomendado)

```bash
python -m venv venv
```

### 4. Activar Entorno Virtual

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

Si aparece un error de política de ejecución en PowerShell, ejecuta:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 5. Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- PySide6 (interfaz gráfica)
- mss (captura de pantalla)
- Pillow (procesamiento de imágenes)
- imageio (creación de GIF/MP4)
- imageio-ffmpeg (codecs de video)
- keyboard (hotkeys globales)
- pywin32 (integración con Windows)

### 6. Ejecutar InstantGIF

```bash
python main.py
```

**IMPORTANTE:** Si las hotkeys no funcionan, ejecuta como administrador:

```powershell
# PowerShell como Administrador
python main.py
```

## ¡Listo!

La aplicación debería abrirse. Presiona **F9** para comenzar tu primera grabación.

## Solución de Problemas de Instalación

### Error: "No module named 'PySide6'"

```bash
pip install PySide6
```

### Error: "keyboard requires root/admin"

- Ejecuta PowerShell/CMD como **Administrador**
- Click derecho en el ícono → "Ejecutar como administrador"

### Error: "mss not found"

```bash
pip install mss
```

### Error al instalar pywin32

```bash
pip install --upgrade pip
pip install pywin32
```

### Las dependencias no se instalan

Prueba instalar una por una:
```bash
pip install PySide6
pip install mss
pip install Pillow
pip install imageio
pip install imageio-ffmpeg
pip install keyboard
pip install pywin32
```

## � Verificar Instalación

Ejecuta este comando para verificar que todo está instalado:

```bash
python -c "import PySide6, mss, PIL, imageio, keyboard; print(' Todas las dependencias instaladas correctamente')"
```

## � Actualizar InstantGIF

Si ya tienes una versión anterior:

```bash
cd InstantGIF
git pull origin main
pip install -r requirements.txt --upgrade
```

## Desinstalar

Para eliminar completamente:

1. Elimina la carpeta `InstantGIF`
2. Si usaste entorno virtual, ya no necesitas hacer nada más
3. Si instalaste globalmente y quieres limpiar:
   ```bash
   pip uninstall PySide6 mss Pillow imageio imageio-ffmpeg keyboard pywin32
   ```

## Instalación Rápida (Una Línea)

Para usuarios avanzados:

```bash
git clone https://github.com/tuusuario/InstantGIF.git && cd InstantGIF && python -m venv venv && .\venv\Scripts\activate && pip install -r requirements.txt && python main.py
```

## � Compilar a Ejecutable (Opcional)

Si quieres un archivo `.exe` sin necesidad de Python:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=assets/icon.ico main.py --name InstantGIF
```

El ejecutable estará en `dist/InstantGIF.exe` - puedes compartirlo sin necesidad de instalar Python.

---

**¿Problemas?** Abre un issue en GitHub con:
- Tu versión de Python (`python --version`)
- Tu versión de Windows
- El error completo que aparece

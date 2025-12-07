# Guía de Uso - InstantGIF

## Inicio Rápido

### 1. Instalación de Dependencias

```bash
# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Ejecutar la Aplicación

```bash
python main.py
```

## Cómo Usar

### Grabación Básica

1. **Presiona F9** (o tu hotkey configurada)
2. **Arrastra** el mouse para seleccionar la región que quieres grabar
3. La grabación comenzará **automáticamente** con la duración configurada
4. Espera a que se procese el GIF/MP4
5. **¡Listo!** El archivo está en la carpeta `output/`

### Configuración Personalizada

#### Parámetros de Grabación

- **Duración**: De 1 a 60 segundos
- **FPS**: De 10 a 60 frames por segundo
  - 15 FPS: Tamaño pequeño, movimientos entrecortados
  - 30 FPS: Balance ideal (recomendado)
  - 60 FPS: Máxima fluidez, archivo grande

- **Formato**:
  - **GIF**: Compatible con todo, tamaño mayor
  - **MP4**: Mejor compresión, requiere reproductor

#### Carpeta de Destino

- Por defecto: `output/` en la carpeta del programa
- Puedes cambiarla en **Configuración → Grabación → Explorar**

### Personalización de Interfaz

Accede a **Configuración** o presiona `Ctrl+,`

#### Tab Apariencia

**Temas disponibles:**
- Claro
- Oscuro

**Colores principales:**
- Azul (por defecto)
- Verde
- Púrpura
- Naranja
- Rojo

**Tipografía:**
- Pequeña (compacto)
- Normal (recomendado)
- Grande (accesibilidad)

**Diseño:**
- Bordes cuadrados
- Bordes redondeados (moderno)
- Activar/desactivar animaciones

#### Tab Atajos

**Personalizar Hotkey:**

1. Haz clic en **"Grabar"**
2. Presiona la combinación de teclas deseada
3. Haz clic en **"Aplicar"**

**Sugerencias:**
- `F9`, `F10`, `F11`, `F12`
- `Ctrl+Shift+R`
- `Alt+Shift+G`

#### Tab Opciones

**Audio:**
- Reproducir sonido al completar

**Portapapeles:**
- Copiar automáticamente al portapapeles

## Características Avanzadas

### Historial de GIFs

El panel derecho muestra tus últimos 5 GIFs:

- **Clic** en miniatura: Ver vista previa
- **Botón "Abrir Carpeta"**: Acceso rápido a la carpeta

### Vista Previa

Después de crear un GIF, se abre automáticamente la vista previa:

- **Abrir carpeta**: Ver el archivo en el explorador
- **Copiar archivo**: Copiar al portapapeles para pegar en otras apps
- **Cerrar**: Volver a la ventana principal

### Atajos de Teclado

| Atajo | Acción |
|-------|--------|
| `F9` | Iniciar selección de área (configurable) |
| `Ctrl+N` | Nueva grabación |
| `Ctrl+,` | Abrir configuración |
| `Ctrl+Q` | Salir |
| `Esc` | Cancelar selección de área |

## Solución de Problemas

### La hotkey no funciona

1. Asegúrate de ejecutar como **Administrador** (requerido en Windows)
2. Verifica que otra aplicación no use la misma hotkey
3. Intenta cambiar la hotkey en Configuración

### El GIF es muy grande

1. **Reduce la duración**: Menos segundos = menos frames
2. **Reduce el FPS**: 15 FPS en lugar de 30
3. **Reduce el área**: Graba una región más pequeña
4. **Usa MP4**: Compresión mucho mejor que GIF

### La grabación está entrecortada

1. **Aumenta el FPS**: Prueba con 30 o 60 FPS
2. **Cierra otras aplicaciones**: Libera recursos del sistema
3. **Graba áreas más pequeñas**: Reduce la carga de procesamiento

### Error al iniciar

1. Verifica que instalaste **todas** las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Asegúrate de usar **Python 3.8 o superior**:
   ```bash
   python --version
   ```

## Compilar a Ejecutable

Para crear un archivo `.exe` distribuible:

```bash
# Instalar PyInstaller
pip install pyinstaller

# Compilar
pyinstaller --onefile --windowed --icon=assets/icon.ico main.py --name InstantGIF

# El .exe estará en dist/InstantGIF.exe
```

**Opciones de compilación:**
- `--onefile`: Un solo archivo ejecutable
- `--windowed`: Sin ventana de consola
- `--icon=`: Ícono personalizado
- `--name=`: Nombre del ejecutable

## Tips y Trucos

### Para GIFs de Tutorial

```
Duración: 5-10 segundos
FPS: 15-20
Formato: GIF
Área: Lo más pequeña posible
```

### Para Demos de Software

```
Duración: 10-15 segundos
FPS: 30
Formato: MP4
Área: Ventana específica
```

### Para Animaciones Fluidas

```
Duración: 3-5 segundos
FPS: 60
Formato: MP4
Área: Pequeña
```

## Reportar Bugs

Si encuentras un error:

1. Revisa `logs/logs.txt` para detalles
2. Crea un issue en GitHub con:
   - Descripción del problema
   - Pasos para reproducir
   - Contenido relevante del log
   - Tu versión de Python y OS

## 🤝 Contribuir

¡Las contribuciones son bienvenidas!

1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Haz commit: `git commit -m 'Añadir funcionalidad X'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para más detalles.

---

**¿Necesitas ayuda?** Abre un issue en GitHub o consulta la documentación completa.

# InstantGIF

**InstantGIF** es una aplicación de escritorio profesional para Windows que permite grabar regiones de tu pantalla y convertirlas en GIFs animados de alta calidad.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows-blue)
![Status](https://img.shields.io/badge/status-active-success)

## Características

### Grabación Profesional
- **Hotkey global** (F9 por defecto) para activar selección de área
- Selección visual de región rectangular con overlay
- Duración y FPS configurables
- Exportación a GIF o MP4
- Barra de progreso en tiempo real

### Personalización Total
- **2 Temas**: Claro y Oscuro
- **5 Colores Accent**: Azul, Verde, Púrpura, Naranja, Rojo
- **3 Tamaños de fuente**: Pequeño, Normal, Grande
- **2 Estilos de bordes**: Cuadrado y Redondeado
- Animaciones activables/desactivables
- Configuración persistente

### Gestión Inteligente
- Vista previa del GIF generado
- Historial de los últimos 5 GIFs (con miniaturas)
- Apertura rápida de carpeta de destino
- Copiar al portapapeles
- Timestamps automáticos en nombres

### Funciones Avanzadas
- Hotkeys personalizables
- Selector de carpeta de destino
- Sonido opcional al completar
- Multihilo (no congela la interfaz)
- Logging completo de errores
- Efectos fade-in/fade-out

## Instalación

### Requisitos Previos
- Python 3.8 o superior
- Windows 10/11
- Permisos de administrador (para hotkeys globales)

### Pasos

1. **Clonar el repositorio**
```bash
git clone https://github.com/Venjyy/InstantGIF.git
cd InstantGIF
```

2. **Crear entorno virtual** (recomendado)
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

## � Uso

### Grabación Rápida
1. Presiona **F9** (o tu hotkey configurada)
2. Arrastra el mouse para seleccionar el área
3. La grabación comenzará automáticamente
4. Espera a que se procese el GIF
5. ¡Listo! El archivo está en `output/`

### Configuración Personalizada
1. Abre la ventana de **Configuración** desde el menú
2. Ajusta:
   - Duración de grabación (segundos)
   - FPS (frames por segundo)
   - Formato de salida (GIF/MP4)
   - Carpeta de destino
3. Personaliza la interfaz según tus preferencias

### Historial
- Los últimos 5 GIFs aparecen en el panel lateral
- Haz clic en la miniatura para vista previa
- Botón "Abrir Carpeta" para acceso rápido

## Estructura del Proyecto

```
InstantGIF/
│
├── main.py                    # Punto de entrada
├── requirements.txt           # Dependencias
├── config.json               # Configuración de usuario
├── README.md                 # Este archivo
│
├── ui/                       # Interfaz de usuario
│   ├── main_window.py       # Ventana principal
│   ├── preview_window.py    # Vista previa de GIF
│   ├── settings_window.py   # Ventana de configuración
│   └── styles.py            # Sistema de temas y estilos
│
├── core/                     # Lógica de negocio
│   ├── recorder.py          # Captura de pantalla
│   ├── gif_builder.py       # Conversión a GIF/MP4
│   ├── region_selector.py   # Selector de área
│   ├── hotkeys.py           # Gestión de hotkeys
│   ├── settings_manager.py  # Persistencia de config
│   └── logger.py            # Sistema de logging
│
├── assets/                   # Recursos
│   └── icon.png             # Ícono de la app
│
├── output/                   # GIFs generados
└── logs/                     # Archivos de log
```

## Tecnologías

- **PySide6**: Framework de interfaz gráfica
- **mss**: Captura de pantalla de alto rendimiento
- **Pillow**: Procesamiento de imágenes
- **imageio**: Creación de GIFs y videos
- **keyboard**: Manejo de hotkeys globales
- **pywin32**: Integración con Windows

## Compilar a Ejecutable

Para distribuir como `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=assets/icon.ico main.py
```

El ejecutable estará en `dist/main.exe`

## 🤝 Contribuir

Las contribuciones son bienvenidas:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Añadir funcionalidad X'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## � Roadmap

- [ ] Soporte para Linux y macOS
- [ ] Edición de GIFs (recortar, añadir texto)
- [ ] Integración con servicios en la nube
- [ ] Compresión avanzada de GIFs
- [ ] Grabación de audio
- [ ] Soporte multi-monitor mejorado

## Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## Apoyo

Si te gusta InstantGIF, considera:

- Dar una estrella al repositorio
- Reportar bugs o sugerir nuevas funcionalidades en [Issues](https://github.com/Venjyy/InstantGIF/issues)
- Contribuir al proyecto

---

**Desarrollado por Venjyy**

[GitHub](https://github.com/Venjyy)

# Changelog

Todos los cambios notables en InstantGIF serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.0.0] - 2025-12-06

### Añadido

#### Funcionalidad Principal
- Grabación de región de pantalla personalizable
- Exportación a GIF y MP4
- Selector visual de región con overlay
- Barra de progreso en tiempo real
- Vista previa de GIFs generados
- Historial de últimos 5 GIFs con miniaturas

#### Sistema de Personalización
- Tema claro y oscuro
- 5 colores accent (azul, verde, púrpura, naranja, rojo)
- 3 tamaños de fuente (pequeña, normal, grande)
- 2 estilos de bordes (cuadrado, redondeado)
- Animaciones activables/desactivables
- Configuración persistente en config.json

#### Hotkeys y Atajos
- Hotkey global configurable (F9 por defecto)
- Grabador interactivo de combinaciones de teclas
- Soporte para múltiples combinaciones (Ctrl, Alt, Shift)
- Atajos de teclado en la interfaz (Ctrl+N, Ctrl+Q, etc.)

#### Interfaz de Usuario
- Ventana principal con panel de controles
- Panel de historial con miniaturas
- Ventana de configuración por tabs (Apariencia, Grabación, Atajos, Opciones)
- Ventana de vista previa con controles de archivo
- Barra de menú completa (Archivo, Edición, Ayuda)
- Barra de estado con información en tiempo real

#### Características Técnicas
- Grabación en multihilo (no congela la UI)
- Construcción de GIF/MP4 en background
- Sistema de logging completo (logs/logs.txt)
- Manejo robusto de errores
- Gestión de memoria eficiente
- Soporte multi-monitor (pantalla principal)

#### Opciones Adicionales
- Sonido opcional al completar
- Auto-copia al portapapeles
- Selector de carpeta de destino personalizado
- Nombres de archivo con timestamp automático
- Botón de apoyo al proyecto

#### Documentación
- README.md completo con badges y características
- INSTALL.md con guía de instalación paso a paso
- USAGE.md con guía de uso detallada
- Script de verificación (verify_install.py)
- Licencia MIT
- .gitignore configurado

### Diseño

- Interfaz moderna con Segoe UI
- Estilos consistentes en todos los componentes
- Animaciones suaves de fade-in/fade-out
- Tooltips informativos
- Indicadores visuales de estado
- Efectos hover en botones
- Scrollbars personalizadas

### Configuración

- Duración: 1-60 segundos (default: 5s)
- FPS: 10-60 (default: 30)
- Formato: GIF o MP4
- Calidad de GIF optimizable
- Compresión de MP4 ajustable

### Dependencias

- PySide6 >= 6.6.0 (UI framework)
- mss >= 9.0.1 (screen capture)
- Pillow >= 10.1.0 (image processing)
- imageio >= 2.33.0 (GIF/video creation)
- imageio-ffmpeg >= 0.4.9 (video codecs)
- keyboard >= 0.13.5 (global hotkeys)
- pywin32 >= 306 (Windows integration)

### Arquitectura

- Separación UI/Core limpia
- Componentes modulares y reutilizables
- Type hints en todo el código
- Docstrings completas
- Arquitectura preparada para extensiones

### Conocidos

- Solo soporta Windows actualmente (Linux/macOS en roadmap)
- Multi-monitor limitado a pantalla principal
- Hotkeys requieren permisos de administrador

###  Notas

Esta es la versión inicial de InstantGIF. El proyecto es completamente open-source
y acepta contribuciones de la comunidad.

---

## [Unreleased]

### Planeado para futuras versiones

- Soporte para Linux y macOS
- Edición básica de GIFs (recortar, añadir texto)
- Compresión avanzada de GIFs
- Grabación de audio
- Soporte multi-monitor completo
- Integración con servicios en la nube
- Modo portable (sin instalación)
- Temas personalizados importables
- Plugins y extensiones

---

**Formato del Changelog:**
- Añadido: Nuevas funcionalidades
-  Cambiado: Cambios en funcionalidades existentes
- Deprecado: Funcionalidades que se eliminarán
- [ERROR] Eliminado: Funcionalidades eliminadas
- Arreglado: Corrección de bugs
-  Seguridad: Correcciones de seguridad

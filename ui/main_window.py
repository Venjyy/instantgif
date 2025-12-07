"""
Ventana principal de InstantGIF.
Interfaz principal de la aplicación con todos los controles y funcionalidades.
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QSpinBox, QProgressBar, QGroupBox, QComboBox,
    QScrollArea, QMessageBox, QMenuBar, QMenu, QStatusBar
)
from PySide6.QtCore import Qt, Signal, QThread, QTimer
from PySide6.QtGui import QAction
from pathlib import Path
from datetime import datetime
import winsound
import os

from core.settings_manager import SettingsManager
from core.logger import get_logger
from core.hotkeys import HotkeyManager
from core.recorder import ScreenRecorder, RecordingSession
from core.gif_builder import GIFBuilder
from core.region_selector import RegionSelector
from ui.styles import StyleManager, create_fade_animation
from ui.settings_window import SettingsWindow
from ui.preview_window import PreviewWindow, GIFThumbnail


class RecordingWorker(QThread):
    """Worker thread para grabación de pantalla."""

    progress = Signal(int, int)  # (current, total)
    finished = Signal(list)  # frames
    error = Signal(str)

    def __init__(self, recorder, region, duration, fps):
        super().__init__()
        self.recorder = recorder
        self.region = region
        self.duration = duration
        self.fps = fps

    def run(self):
        """Ejecuta la grabación."""
        try:
            self.recorder.on_progress = lambda c, t: self.progress.emit(c, t)
            self.recorder.on_recording_complete = lambda f: self.finished.emit(
                f)

            self.recorder.start_recording(self.region, self.duration, self.fps)

        except Exception as e:
            self.error.emit(str(e))


class BuildWorker(QThread):
    """Worker thread para construcción de GIF/MP4."""

    progress = Signal(int, int)
    finished = Signal(str, int)  # (path, size)
    error = Signal(str)

    def __init__(self, builder, frames, output_path, fps, output_format):
        super().__init__()
        self.builder = builder
        self.frames = frames
        self.output_path = output_path
        self.fps = fps
        self.output_format = output_format

    def run(self):
        """Ejecuta la construcción."""
        try:
            self.builder.on_progress = lambda c, t: self.progress.emit(c, t)
            self.builder.on_complete = lambda p, s: self.finished.emit(p, s)
            self.builder.on_error = lambda e: self.error.emit(e)

            self.builder.create_file(
                self.frames,
                self.output_path,
                self.fps,
                self.output_format
            )

        except Exception as e:
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    """Ventana principal de InstantGIF."""

    def __init__(self):
        super().__init__()

        # Inicializar componentes
        self.settings = SettingsManager()
        self.logger = get_logger()
        self.hotkey_manager = HotkeyManager()
        self.recorder = ScreenRecorder()
        self.gif_builder = GIFBuilder()

        # Estado
        self.current_region = None
        self.current_session = None
        self.history_files = []

        # Estilo
        self.style_manager = StyleManager(
            theme=self.settings.get_theme(),
            accent=self.settings.get_accent_color(),
            font_size=self.settings.get_font_size(),
            border_style=self.settings.get_border_style()
        )

        # Configurar ventana
        self.setWindowTitle("InstantGIF - Grabador de Pantalla a GIF")
        self.setMinimumSize(900, 600)

        self._setup_ui()
        self._apply_styles()
        self._setup_hotkeys()
        self._load_history()

        self.logger.log_app_start()
        self._update_status("Listo")

    def _setup_ui(self):
        """Configura la interfaz de usuario."""
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)

        # Panel izquierdo (controles)
        left_panel = self._create_left_panel()
        main_layout.addWidget(left_panel, stretch=2)

        # Panel derecho (historial)
        right_panel = self._create_right_panel()
        main_layout.addWidget(right_panel, stretch=1)

        # Menú
        self._create_menu_bar()

        # Barra de estado
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

    def _create_left_panel(self) -> QWidget:
        """Crea el panel izquierdo con controles."""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # Título
        title = QLabel("InstantGIF")
        title.setObjectName("titleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("Graba tu pantalla y crea GIFs animados")
        subtitle.setObjectName("secondaryLabel")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle)

        layout.addSpacing(20)

        # Grupo de configuración
        config_group = QGroupBox("Configuración de Grabación")
        config_layout = QVBoxLayout()

        # Duración
        duration_layout = QHBoxLayout()
        duration_layout.addWidget(QLabel("Duración (seg):"))
        self.duration_spin = QSpinBox()
        self.duration_spin.setRange(1, 60)
        self.duration_spin.setValue(self.settings.get_recording_duration())
        duration_layout.addWidget(self.duration_spin)
        duration_layout.addStretch()
        config_layout.addLayout(duration_layout)

        # FPS
        fps_layout = QHBoxLayout()
        fps_layout.addWidget(QLabel("FPS:"))
        self.fps_spin = QSpinBox()
        self.fps_spin.setRange(10, 60)
        self.fps_spin.setValue(self.settings.get_fps())
        fps_layout.addWidget(self.fps_spin)
        fps_layout.addStretch()
        config_layout.addLayout(fps_layout)

        # Formato
        format_layout = QHBoxLayout()
        format_layout.addWidget(QLabel("Formato:"))
        self.format_combo = QComboBox()
        self.format_combo.addItems(["GIF", "MP4"])
        current_format = self.settings.get_output_format()
        self.format_combo.setCurrentText(current_format.upper())
        format_layout.addWidget(self.format_combo)
        format_layout.addStretch()
        config_layout.addLayout(format_layout)

        config_group.setLayout(config_layout)
        layout.addWidget(config_group)

        # Grupo de región
        region_group = QGroupBox("Región a Grabar")
        region_layout = QVBoxLayout()

        self.region_label = QLabel("Ninguna región seleccionada")
        self.region_label.setObjectName("secondaryLabel")
        self.region_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        region_layout.addWidget(self.region_label)

        self.select_region_btn = QPushButton("Seleccionar Área")
        self.select_region_btn.clicked.connect(self._select_region)
        region_layout.addWidget(self.select_region_btn)

        region_group.setLayout(region_layout)
        layout.addWidget(region_group)

        # Botones de acción
        self.record_btn = QPushButton("🔴 Iniciar Grabación")
        self.record_btn.setEnabled(False)
        self.record_btn.clicked.connect(self._start_recording)
        layout.addWidget(self.record_btn)

        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.setObjectName("dangerButton")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.clicked.connect(self._cancel_recording)
        layout.addWidget(self.cancel_btn)

        # Barra de progreso
        progress_group = QGroupBox("Progreso")
        progress_layout = QVBoxLayout()

        self.status_label = QLabel("Estado: Idle")
        self.status_label.setObjectName("subtitleLabel")
        progress_layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        progress_layout.addWidget(self.progress_bar)

        progress_group.setLayout(progress_layout)
        layout.addWidget(progress_group)

        layout.addStretch()

        # Botón de configuración
        settings_btn = QPushButton("Configuración")
        settings_btn.setObjectName("secondaryButton")
        settings_btn.clicked.connect(self._open_settings)
        layout.addWidget(settings_btn)

        return panel

    def _create_right_panel(self) -> QWidget:
        """Crea el panel derecho con historial."""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # Título
        title = QLabel("Historial Reciente")
        title.setObjectName("titleLabel")
        layout.addWidget(title)

        # Área de scroll para miniaturas
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.history_widget = QWidget()
        self.history_layout = QVBoxLayout(self.history_widget)
        self.history_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        scroll.setWidget(self.history_widget)
        layout.addWidget(scroll)

        # Botón para abrir carpeta
        open_folder_btn = QPushButton("Abrir Carpeta de Salida")
        open_folder_btn.setObjectName("secondaryButton")
        open_folder_btn.clicked.connect(self._open_output_folder)
        layout.addWidget(open_folder_btn)

        return panel

    def _create_menu_bar(self):
        """Crea la barra de menú."""
        menubar = self.menuBar()

        # Menú Archivo
        file_menu = menubar.addMenu("&Archivo")

        new_action = QAction("&Nueva Grabación", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self._select_region)
        file_menu.addAction(new_action)

        file_menu.addSeparator()

        exit_action = QAction("&Salir", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Menú Edición
        edit_menu = menubar.addMenu("&Edición")

        settings_action = QAction("&Configuración", self)
        settings_action.setShortcut("Ctrl+,")
        settings_action.triggered.connect(self._open_settings)
        edit_menu.addAction(settings_action)

        # Menú Ayuda
        help_menu = menubar.addMenu("&Ayuda")

        about_action = QAction("&Acerca de", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

        support_action = QAction("&Apoyar Proyecto", self)
        support_action.triggered.connect(self._show_support)
        help_menu.addAction(support_action)

    def _setup_hotkeys(self):
        """Configura las hotkeys globales."""
        hotkey = self.settings.get_hotkey()
        self.hotkey_manager.register_hotkey(hotkey, self._on_hotkey_pressed)
        self.logger.info(f"Hotkey configurada: {hotkey}")

    def _on_hotkey_pressed(self):
        """Callback cuando se presiona la hotkey."""
        self.logger.log_hotkey_triggered(self.settings.get_hotkey())

        # Activar selección de región
        if not self.recorder.is_recording():
            self._select_region()

    def _select_region(self):
        """Inicia la selección de región."""
        try:
            accent = self.style_manager.get_accent_colors()

            self.region_selector = RegionSelector(accent['primary'])
            self.region_selector.region_selected.connect(
                self._on_region_selected)
            self.region_selector.selection_cancelled.connect(
                self._on_selection_cancelled)
            self.region_selector.showFullScreen()

            self._update_status("Seleccionando región...")

        except Exception as e:
            self.logger.log_error_with_context("selección de región", e)
            self._show_error("Error al iniciar selección de región")

    def _on_region_selected(self, region: tuple):
        """
        Callback cuando se selecciona una región.

        Args:
            region: Tupla (x, y, width, height)
        """
        self.current_region = region
        x, y, w, h = region

        self.region_label.setText(f"✓ Región: {w}×{h} px")
        self.record_btn.setEnabled(True)

        self._update_status(f"Región seleccionada: {w}×{h}")
        self.logger.info(f"Región configurada: {w}×{h} en ({x}, {y})")

    def _on_selection_cancelled(self):
        """Callback cuando se cancela la selección."""
        self._update_status("Selección cancelada")

    def _start_recording(self):
        """Inicia la grabación."""
        if not self.current_region:
            self._show_error("Selecciona una región primero")
            return

        try:
            duration = self.duration_spin.value()
            fps = self.fps_spin.value()
            output_format = self.format_combo.currentText().lower()

            # Crear sesión
            self.current_session = RecordingSession(
                self.current_region,
                duration,
                fps,
                output_format
            )

            # Deshabilitar controles
            self._set_recording_state(True)

            # Iniciar grabación en thread
            self.recording_worker = RecordingWorker(
                self.recorder,
                self.current_region,
                duration,
                fps
            )
            self.recording_worker.progress.connect(self._on_recording_progress)
            self.recording_worker.finished.connect(self._on_recording_finished)
            self.recording_worker.error.connect(self._on_recording_error)
            self.recording_worker.start()

            self._update_status("Grabando...")
            self.logger.info("Grabación iniciada")

        except Exception as e:
            self.logger.log_error_with_context("inicio de grabación", e)
            self._show_error("Error al iniciar grabación")
            self._set_recording_state(False)

    def _on_recording_progress(self, current: int, total: int):
        """
        Actualiza el progreso de grabación.

        Args:
            current: Frame actual
            total: Total de frames
        """
        progress = int((current / total) * 100)
        self.progress_bar.setValue(progress)
        self._update_status(f"Grabando... {progress}%")

    def _on_recording_finished(self, frames: list):
        """
        Callback cuando termina la grabación.

        Args:
            frames: Frames capturados
        """
        self.current_session.frames = frames
        self._update_status("Procesando...")
        self.logger.info(f"Grabación completada: {len(frames)} frames")

        # Iniciar construcción del GIF/MP4
        self._build_output()

    def _on_recording_error(self, error: str):
        """
        Callback cuando hay error en grabación.

        Args:
            error: Mensaje de error
        """
        self.logger.error(f"Error en grabación: {error}")
        self._show_error(f"Error durante la grabación: {error}")
        self._set_recording_state(False)
        self._update_status("Error en grabación")

    def _build_output(self):
        """Construye el archivo de salida (GIF o MP4)."""
        try:
            if not self.current_session or not self.current_session.frames:
                return

            # Generar nombre de archivo
            output_folder = self.settings.get_output_folder()
            filename = self.current_session.get_filename()
            output_path = str(Path(output_folder) / filename)

            # Iniciar construcción en thread
            self.build_worker = BuildWorker(
                self.gif_builder,
                self.current_session.frames,
                output_path,
                self.current_session.fps,
                self.current_session.output_format
            )
            self.build_worker.progress.connect(self._on_build_progress)
            self.build_worker.finished.connect(self._on_build_finished)
            self.build_worker.error.connect(self._on_build_error)
            self.build_worker.start()

            self.progress_bar.setValue(0)
            self._update_status("Creando archivo...")

        except Exception as e:
            self.logger.log_error_with_context("construcción de archivo", e)
            self._show_error("Error al crear archivo")
            self._set_recording_state(False)

    def _on_build_progress(self, current: int, total: int):
        """Actualiza el progreso de construcción."""
        progress = int((current / total) * 100)
        self.progress_bar.setValue(progress)
        self._update_status(f"Procesando... {progress}%")

    def _on_build_finished(self, output_path: str, file_size: int):
        """
        Callback cuando termina la construcción.

        Args:
            output_path: Ruta del archivo creado
            file_size: Tamaño del archivo
        """
        self.current_session.output_file = output_path
        self.current_session.file_size = file_size

        self.progress_bar.setValue(100)
        self._update_status("¡Completado!")

        # Limpiar frames de memoria
        self.current_session.frames = []
        self.recorder.clear_frames()

        # Añadir al historial
        self._add_to_history(output_path)

        # Reproducir sonido si está habilitado
        if self.settings.get_sound_on_completion():
            try:
                winsound.MessageBeep(winsound.MB_ICONASTERISK)
            except:
                pass

        # Auto-copiar si está habilitado
        if self.settings.get_auto_copy():
            self._copy_file_to_clipboard(output_path)

        # Mostrar vista previa
        self._show_preview(output_path)

        # Restaurar controles
        self._set_recording_state(False)

        self.logger.info(f"Proceso completado: {output_path}")

    def _on_build_error(self, error: str):
        """Callback cuando hay error en construcción."""
        self.logger.error(f"Error en construcción: {error}")
        self._show_error(f"Error al crear archivo: {error}")
        self._set_recording_state(False)
        self._update_status("Error al procesar")

    def _cancel_recording(self):
        """Cancela la grabación actual."""
        self.recorder.stop_recording()
        self._set_recording_state(False)
        self._update_status("Grabación cancelada")
        self.logger.log_recording_cancelled()

    def _set_recording_state(self, recording: bool):
        """
        Cambia el estado de los controles durante grabación.

        Args:
            recording: Si está grabando
        """
        # Deshabilitar controles durante grabación
        self.duration_spin.setEnabled(not recording)
        self.fps_spin.setEnabled(not recording)
        self.format_combo.setEnabled(not recording)
        self.select_region_btn.setEnabled(not recording)
        self.record_btn.setEnabled(not recording)
        self.cancel_btn.setEnabled(recording)

        if not recording:
            self.progress_bar.setValue(0)

    def _add_to_history(self, file_path: str):
        """
        Añade un archivo al historial.

        Args:
            file_path: Ruta del archivo
        """
        # Añadir al principio de la lista
        if file_path in self.history_files:
            self.history_files.remove(file_path)

        self.history_files.insert(0, file_path)

        # Mantener solo últimos 5
        self.history_files = self.history_files[:5]

        # Actualizar UI
        self._refresh_history_ui()

    def _refresh_history_ui(self):
        """Actualiza la UI del historial."""
        # Limpiar layout
        while self.history_layout.count():
            item = self.history_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        # Añadir miniaturas
        for file_path in self.history_files:
            if Path(file_path).exists():
                thumbnail = GIFThumbnail(file_path)
                self.history_layout.addWidget(thumbnail)

        if not self.history_files:
            no_history_label = QLabel("No hay archivos recientes")
            no_history_label.setObjectName("secondaryLabel")
            no_history_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.history_layout.addWidget(no_history_label)

    def _load_history(self):
        """Carga el historial desde la carpeta de salida."""
        try:
            output_folder = Path(self.settings.get_output_folder())

            if not output_folder.exists():
                return

            # Buscar archivos GIF y MP4
            files = []
            for ext in ['*.gif', '*.mp4']:
                files.extend(output_folder.glob(ext))

            # Ordenar por fecha de modificación (más recientes primero)
            files.sort(key=lambda f: f.stat().st_mtime, reverse=True)

            # Tomar los primeros 5
            self.history_files = [str(f) for f in files[:5]]

            self._refresh_history_ui()

        except Exception as e:
            self.logger.log_error_with_context("carga de historial", e)

    def _show_preview(self, file_path: str):
        """
        Muestra la ventana de vista previa.

        Args:
            file_path: Ruta del archivo
        """
        try:
            preview = PreviewWindow(file_path, self)
            preview.exec()
        except Exception as e:
            self.logger.log_error_with_context("vista previa", e)

    def _open_output_folder(self):
        """Abre la carpeta de salida."""
        try:
            folder = self.settings.get_output_folder()

            if os.name == 'nt':  # Windows
                os.startfile(folder)

            self.logger.info(f"Carpeta abierta: {folder}")

        except Exception as e:
            self.logger.log_error_with_context("apertura de carpeta", e)

    def _copy_file_to_clipboard(self, file_path: str):
        """Copia un archivo al portapapeles."""
        try:
            from PySide6.QtGui import QClipboard
            from PySide6.QtWidgets import QApplication
            from PySide6.QtCore import QUrl, QMimeData

            clipboard = QApplication.clipboard()
            mime_data = QMimeData()

            url = QUrl.fromLocalFile(file_path)
            mime_data.setUrls([url])

            clipboard.setMimeData(mime_data)

            self.logger.log_clipboard_copy(file_path)

        except Exception as e:
            self.logger.log_error_with_context("copia al portapapeles", e)

    def _open_settings(self):
        """Abre la ventana de configuración."""
        try:
            settings_window = SettingsWindow(self.settings, self)
            settings_window.theme_changed.connect(self._on_theme_changed)
            settings_window.settings_changed.connect(self._on_settings_changed)
            settings_window.exec()

        except Exception as e:
            self.logger.log_error_with_context("apertura de configuración", e)

    def _on_theme_changed(self, theme: str, accent: str):
        """Callback cuando cambia el tema."""
        self.style_manager.theme = theme
        self.style_manager.accent = accent
        self._apply_styles()

        self.logger.log_theme_changed(theme, accent)

    def _on_settings_changed(self):
        """Callback cuando cambian las configuraciones."""
        # Recargar configuraciones
        self.duration_spin.setValue(self.settings.get_recording_duration())
        self.fps_spin.setValue(self.settings.get_fps())
        self.format_combo.setCurrentText(
            self.settings.get_output_format().upper())

        # Actualizar hotkeys
        self.hotkey_manager.unregister_all()
        self._setup_hotkeys()

    def _apply_styles(self):
        """Aplica los estilos actuales."""
        stylesheet = self.style_manager.get_stylesheet()
        self.setStyleSheet(stylesheet)

    def _update_status(self, message: str):
        """
        Actualiza el mensaje de estado.

        Args:
            message: Mensaje a mostrar
        """
        self.status_label.setText(f"Estado: {message}")
        self.status_bar.showMessage(message)

    def _show_error(self, message: str):
        """Muestra un mensaje de error."""
        QMessageBox.critical(self, "Error", message)

    def _show_about(self):
        """Muestra el diálogo Acerca de."""
        about_text = """
        <h2>InstantGIF v1.0</h2>
        <p>Aplicación profesional para grabar pantalla y crear GIFs animados.</p>
        <p><b>Características:</b></p>
        <ul>
            <li>Grabación de región personalizada</li>
            <li>Exportación a GIF y MP4</li>
            <li>Interfaz totalmente personalizable</li>
            <li>Hotkeys globales configurables</li>
        </ul>
        <p>Desarrollado usando Python y PySide6</p>
        """
        QMessageBox.about(self, "Acerca de InstantGIF", about_text)

    def _show_support(self):
        """Muestra información de apoyo."""
        support_text = """
        <h3>Apoya este proyecto</h3>
        <p>Si InstantGIF te resulta útil, considera apoyar su desarrollo:</p>
        <p><a href="https://github.com/Venjyy/InstantGIF">GitHub</a> | 
           <a href="https://github.com/Venjyy/InstantGIF/issues">Reportar Issues</a></p>
        <p>¡Gracias por tu apoyo!</p>
        """
        QMessageBox.information(self, "Apoyar Proyecto", support_text)

    def fade_in(self):
        """Efecto fade-in al abrir."""
        animation = create_fade_animation(
            self,
            0.0,
            1.0,
            self.style_manager.get_animation_duration(True)
        )
        animation.start()

    def closeEvent(self, event):
        """Maneja el cierre de la ventana."""
        try:
            # Detener grabación si está activa
            if self.recorder and self.recorder.is_recording():
                self.recorder.stop_recording()

            # Limpiar hotkeys
            if self.hotkey_manager:
                self.hotkey_manager.cleanup()

            # Log de cierre
            if self.logger:
                self.logger.log_app_close()

        except Exception as e:
            print(f"Error durante el cierre: {e}")
        finally:
            # Aceptar el evento de cierre siempre
            event.accept()

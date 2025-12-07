"""
Ventana de configuración de InstantGIF.
Permite personalizar tema, colores, hotkeys y otras opciones.
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QCheckBox, QGroupBox, QSpinBox, QLineEdit,
    QFileDialog, QTabWidget, QWidget, QMessageBox
)
from PySide6.QtCore import Qt, Signal
from core.settings_manager import SettingsManager
from core.hotkeys import HotkeyRecorder, format_hotkey_display
from core.logger import get_logger
import winsound


class SettingsWindow(QDialog):
    """Ventana de configuración de la aplicación."""

    # Señales
    settings_changed = Signal()
    theme_changed = Signal(str, str)  # (theme, accent)
    hotkey_changed = Signal(str)

    def __init__(self, settings: SettingsManager, parent=None):
        """
        Inicializa la ventana de configuración.

        Args:
            settings: Gestor de configuración
            parent: Widget padre
        """
        super().__init__(parent)

        self.settings = settings
        self.logger = get_logger()
        self.hotkey_recorder = HotkeyRecorder()

        self.setWindowTitle("Configuración - InstantGIF")
        self.setMinimumSize(600, 500)
        self.setModal(True)

        self._setup_ui()
        self._load_current_settings()

    def _setup_ui(self):
        """Configura la interfaz de usuario."""
        layout = QVBoxLayout(self)

        # Tabs para organizar configuraciones
        tabs = QTabWidget()

        # Tab de apariencia
        tabs.addTab(self._create_appearance_tab(), "Apariencia")

        # Tab de grabación
        tabs.addTab(self._create_recording_tab(), "Grabación")

        # Tab de hotkeys
        tabs.addTab(self._create_hotkeys_tab(), "Atajos")

        # Tab de opciones adicionales
        tabs.addTab(self._create_misc_tab(), "Opciones")

        layout.addWidget(tabs)

        # Botones de acción
        button_layout = QHBoxLayout()

        self.reset_btn = QPushButton("Restablecer todo")
        self.reset_btn.setObjectName("secondaryButton")
        self.reset_btn.clicked.connect(self._reset_all_settings)

        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.setObjectName("secondaryButton")
        self.cancel_btn.clicked.connect(self.reject)

        self.apply_btn = QPushButton("Aplicar")
        self.apply_btn.clicked.connect(self._apply_settings)

        button_layout.addWidget(self.reset_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.cancel_btn)
        button_layout.addWidget(self.apply_btn)

        layout.addLayout(button_layout)

    def _create_appearance_tab(self) -> QWidget:
        """Crea el tab de apariencia."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Grupo de tema
        theme_group = QGroupBox("Tema")
        theme_layout = QVBoxLayout()

        # Selector de tema
        theme_h_layout = QHBoxLayout()
        theme_h_layout.addWidget(QLabel("Tema:"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Claro", "Oscuro"])
        theme_h_layout.addWidget(self.theme_combo)
        theme_layout.addLayout(theme_h_layout)

        # Selector de color accent
        accent_h_layout = QHBoxLayout()
        accent_h_layout.addWidget(QLabel("Color principal:"))
        self.accent_combo = QComboBox()
        self.accent_combo.addItem("🔵 Azul", "blue")
        self.accent_combo.addItem("🟢 Verde", "green")
        self.accent_combo.addItem("🟣 Púrpura", "purple")
        self.accent_combo.addItem("🟠 Naranja", "orange")
        self.accent_combo.addItem("🔴 Rojo", "red")
        accent_h_layout.addWidget(self.accent_combo)
        theme_layout.addLayout(accent_h_layout)

        theme_group.setLayout(theme_layout)
        layout.addWidget(theme_group)

        # Grupo de tipografía
        font_group = QGroupBox("Tipografía")
        font_layout = QVBoxLayout()

        font_h_layout = QHBoxLayout()
        font_h_layout.addWidget(QLabel("Tamaño de fuente:"))
        self.font_combo = QComboBox()
        self.font_combo.addItems(["Pequeña", "Normal", "Grande"])
        font_h_layout.addWidget(self.font_combo)
        font_layout.addLayout(font_h_layout)

        font_group.setLayout(font_layout)
        layout.addWidget(font_group)

        # Grupo de diseño
        design_group = QGroupBox("Diseño")
        design_layout = QVBoxLayout()

        border_h_layout = QHBoxLayout()
        border_h_layout.addWidget(QLabel("Estilo de bordes:"))
        self.border_combo = QComboBox()
        self.border_combo.addItems(["Cuadrados", "Redondeados"])
        border_h_layout.addWidget(self.border_combo)
        design_layout.addLayout(border_h_layout)

        self.animations_check = QCheckBox("Activar animaciones")
        design_layout.addWidget(self.animations_check)

        design_group.setLayout(design_layout)
        layout.addWidget(design_group)

        layout.addStretch()
        return widget

    def _create_recording_tab(self) -> QWidget:
        """Crea el tab de configuración de grabación."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Grupo de parámetros
        params_group = QGroupBox("Parámetros de grabación")
        params_layout = QVBoxLayout()

        # Duración
        duration_layout = QHBoxLayout()
        duration_layout.addWidget(QLabel("Duración (segundos):"))
        self.duration_spin = QSpinBox()
        self.duration_spin.setRange(1, 60)
        self.duration_spin.setValue(5)
        duration_layout.addWidget(self.duration_spin)
        duration_layout.addStretch()
        params_layout.addLayout(duration_layout)

        # FPS
        fps_layout = QHBoxLayout()
        fps_layout.addWidget(QLabel("FPS (frames/segundo):"))
        self.fps_spin = QSpinBox()
        self.fps_spin.setRange(10, 60)
        self.fps_spin.setValue(30)
        fps_layout.addWidget(self.fps_spin)
        fps_layout.addStretch()
        params_layout.addLayout(fps_layout)

        params_group.setLayout(params_layout)
        layout.addWidget(params_group)

        # Grupo de formato
        format_group = QGroupBox("Formato de salida")
        format_layout = QVBoxLayout()

        format_h_layout = QHBoxLayout()
        format_h_layout.addWidget(QLabel("Formato:"))
        self.format_combo = QComboBox()
        self.format_combo.addItems(["GIF", "MP4"])
        format_h_layout.addWidget(self.format_combo)
        format_h_layout.addStretch()
        format_layout.addLayout(format_h_layout)

        format_group.setLayout(format_layout)
        layout.addWidget(format_group)

        # Grupo de carpeta de destino
        folder_group = QGroupBox("Carpeta de destino")
        folder_layout = QVBoxLayout()

        folder_h_layout = QHBoxLayout()
        self.folder_edit = QLineEdit()
        self.folder_edit.setPlaceholderText("Carpeta de salida...")
        folder_h_layout.addWidget(self.folder_edit)

        self.browse_btn = QPushButton("Explorar...")
        self.browse_btn.setObjectName("secondaryButton")
        self.browse_btn.clicked.connect(self._browse_folder)
        folder_h_layout.addWidget(self.browse_btn)

        folder_layout.addLayout(folder_h_layout)
        folder_group.setLayout(folder_layout)
        layout.addWidget(folder_group)

        layout.addStretch()
        return widget

    def _create_hotkeys_tab(self) -> QWidget:
        """Crea el tab de hotkeys."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Grupo de hotkey principal
        hotkey_group = QGroupBox("Atajo de teclado principal")
        hotkey_layout = QVBoxLayout()

        info_label = QLabel(
            "Presiona el botón y luego la combinación de teclas que deseas usar."
        )
        info_label.setObjectName("secondaryLabel")
        info_label.setWordWrap(True)
        hotkey_layout.addWidget(info_label)

        hotkey_h_layout = QHBoxLayout()
        hotkey_h_layout.addWidget(QLabel("Iniciar selección:"))

        self.hotkey_edit = QLineEdit()
        self.hotkey_edit.setReadOnly(True)
        self.hotkey_edit.setPlaceholderText("F9")
        hotkey_h_layout.addWidget(self.hotkey_edit)

        self.record_hotkey_btn = QPushButton("Grabar")
        self.record_hotkey_btn.setObjectName("secondaryButton")
        self.record_hotkey_btn.setCheckable(True)
        self.record_hotkey_btn.clicked.connect(self._toggle_hotkey_recording)
        hotkey_h_layout.addWidget(self.record_hotkey_btn)

        hotkey_layout.addLayout(hotkey_h_layout)

        hotkey_group.setLayout(hotkey_layout)
        layout.addWidget(hotkey_group)

        layout.addStretch()
        return widget

    def _create_misc_tab(self) -> QWidget:
        """Crea el tab de opciones misceláneas."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Grupo de audio
        audio_group = QGroupBox("Audio")
        audio_layout = QVBoxLayout()

        self.sound_check = QCheckBox("Reproducir sonido al completar")
        audio_layout.addWidget(self.sound_check)

        test_sound_layout = QHBoxLayout()
        test_sound_layout.addStretch()
        self.test_sound_btn = QPushButton("Probar sonido")
        self.test_sound_btn.setObjectName("secondaryButton")
        self.test_sound_btn.clicked.connect(self._test_sound)
        test_sound_layout.addWidget(self.test_sound_btn)
        audio_layout.addLayout(test_sound_layout)

        audio_group.setLayout(audio_layout)
        layout.addWidget(audio_group)

        # Grupo de portapapeles
        clipboard_group = QGroupBox("Portapapeles")
        clipboard_layout = QVBoxLayout()

        self.auto_copy_check = QCheckBox(
            "Copiar automáticamente al portapapeles al completar"
        )
        clipboard_layout.addWidget(self.auto_copy_check)

        clipboard_group.setLayout(clipboard_layout)
        layout.addWidget(clipboard_group)

        layout.addStretch()
        return widget

    def _load_current_settings(self):
        """Carga la configuración actual en los controles."""
        # Apariencia
        theme = self.settings.get_theme()
        self.theme_combo.setCurrentText(
            "Claro" if theme == "light" else "Oscuro")

        accent = self.settings.get_accent_color()
        accent_index = self.accent_combo.findData(accent)
        if accent_index >= 0:
            self.accent_combo.setCurrentIndex(accent_index)

        font_size = self.settings.get_font_size()
        font_map = {"small": "Pequeña", "normal": "Normal", "large": "Grande"}
        self.font_combo.setCurrentText(font_map.get(font_size, "Normal"))

        border_style = self.settings.get_border_style()
        self.border_combo.setCurrentText(
            "Cuadrados" if border_style == "square" else "Redondeados"
        )

        self.animations_check.setChecked(
            self.settings.get_animations_enabled())

        # Grabación
        self.duration_spin.setValue(self.settings.get_recording_duration())
        self.fps_spin.setValue(self.settings.get_fps())

        output_format = self.settings.get_output_format()
        self.format_combo.setCurrentText(output_format.upper())

        self.folder_edit.setText(self.settings.get_output_folder())

        # Hotkeys
        hotkey = self.settings.get_hotkey()
        self.hotkey_edit.setText(format_hotkey_display(hotkey))

        # Misceláneas
        self.sound_check.setChecked(self.settings.get_sound_on_completion())
        self.auto_copy_check.setChecked(self.settings.get_auto_copy())

    def _apply_settings(self):
        """Aplica los cambios de configuración."""
        try:
            # Apariencia
            theme = "light" if self.theme_combo.currentText() == "Claro" else "dark"
            accent = self.accent_combo.currentData()

            font_map = {"Pequeña": "small",
                        "Normal": "normal", "Grande": "large"}
            font_size = font_map.get(self.font_combo.currentText(), "normal")

            border_style = "square" if self.border_combo.currentText() == "Cuadrados" else "rounded"
            animations = self.animations_check.isChecked()

            # Guardar apariencia
            self.settings.set_theme(theme)
            self.settings.set_accent_color(accent)
            self.settings.set_font_size(font_size)
            self.settings.set_border_style(border_style)
            self.settings.set_animations_enabled(animations)

            # Emitir cambio de tema
            self.theme_changed.emit(theme, accent)

            # Grabación
            self.settings.set_recording_duration(self.duration_spin.value())
            self.settings.set_fps(self.fps_spin.value())
            self.settings.set_output_format(
                self.format_combo.currentText().lower())
            self.settings.set_output_folder(self.folder_edit.text())

            # Hotkey (si cambió)
            current_hotkey = self.settings.get_hotkey()
            new_hotkey_display = self.hotkey_edit.text()

            # TODO: Convertir display a formato interno si cambió

            # Misceláneas
            self.settings.set_sound_on_completion(self.sound_check.isChecked())
            self.settings.set_auto_copy(self.auto_copy_check.isChecked())

            # Emitir señal de cambios
            self.settings_changed.emit()

            self.logger.info("Configuración aplicada correctamente")
            self.accept()

        except Exception as e:
            self.logger.log_error_with_context(
                "aplicación de configuración", e)
            QMessageBox.critical(
                self,
                "Error",
                f"Error al aplicar configuración: {str(e)}"
            )

    def _reset_all_settings(self):
        """Restablece toda la configuración a valores por defecto."""
        reply = QMessageBox.question(
            self,
            "Confirmar",
            "¿Estás seguro de restablecer toda la configuración a valores por defecto?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.settings.reset_to_defaults()
            self._load_current_settings()
            self.logger.info(
                "Configuración restablecida a valores por defecto")

    def _browse_folder(self):
        """Abre diálogo para seleccionar carpeta de destino."""
        folder = QFileDialog.getExistingDirectory(
            self,
            "Seleccionar carpeta de destino",
            self.folder_edit.text()
        )

        if folder:
            self.folder_edit.setText(folder)

    def _toggle_hotkey_recording(self, checked: bool):
        """
        Activa/desactiva la grabación de hotkey.

        Args:
            checked: Si el botón está presionado
        """
        if checked:
            self.record_hotkey_btn.setText("Presiona teclas...")
            self.hotkey_edit.setText("")
            self.hotkey_recorder.start_recording(self._on_hotkey_recorded)
        else:
            hotkey = self.hotkey_recorder.stop_recording()
            self.record_hotkey_btn.setText("Grabar")

            if hotkey:
                self.hotkey_edit.setText(format_hotkey_display(hotkey))

    def _on_hotkey_recorded(self, hotkey: str):
        """
        Callback cuando se graba una hotkey.

        Args:
            hotkey: Hotkey grabada
        """
        self.record_hotkey_btn.setChecked(False)
        self.record_hotkey_btn.setText("Grabar")

    def _test_sound(self):
        """Prueba el sonido de completado."""
        try:
            # Sonido de Windows "Asterisk"
            winsound.MessageBeep(winsound.MB_ICONASTERISK)
        except Exception as e:
            self.logger.log_error_with_context("prueba de sonido", e)

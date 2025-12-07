"""
Ventana de vista previa para GIFs generados.
Muestra el GIF animado y permite realizar acciones sobre él.
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QWidget, QSizePolicy
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QImage, QMovie
from pathlib import Path
import os
import subprocess
from core.logger import get_logger


class PreviewWindow(QDialog):
    """Ventana de vista previa de GIF."""

    def __init__(self, gif_path: str, parent=None):
        """
        Inicializa la ventana de vista previa.

        Args:
            gif_path: Ruta al archivo GIF
            parent: Widget padre
        """
        super().__init__(parent)

        self.gif_path = gif_path
        self.logger = get_logger()

        self.setWindowTitle("Vista Previa - InstantGIF")
        self.setMinimumSize(400, 400)

        self._setup_ui()
        self._load_gif()

    def _setup_ui(self):
        """Configura la interfaz de usuario."""
        layout = QVBoxLayout(self)

        # Título con info del archivo
        file_name = Path(self.gif_path).name
        title_label = QLabel(file_name)
        title_label.setObjectName("titleLabel")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        # Info del archivo
        self.info_label = QLabel()
        self.info_label.setObjectName("secondaryLabel")
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.info_label)

        # Contenedor del GIF
        gif_container = QWidget()
        gif_container.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        gif_layout = QVBoxLayout(gif_container)
        gif_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Label para mostrar el GIF
        self.gif_label = QLabel()
        self.gif_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gif_label.setScaledContents(False)
        gif_layout.addWidget(self.gif_label)

        layout.addWidget(gif_container)

        # Botones de acción
        button_layout = QHBoxLayout()

        self.open_folder_btn = QPushButton("Abrir carpeta")
        self.open_folder_btn.setObjectName("secondaryButton")
        self.open_folder_btn.clicked.connect(self._open_folder)

        self.copy_btn = QPushButton("Copiar archivo")
        self.copy_btn.setObjectName("secondaryButton")
        self.copy_btn.clicked.connect(self._copy_to_clipboard)

        self.close_btn = QPushButton("Cerrar")
        self.close_btn.clicked.connect(self.accept)

        button_layout.addWidget(self.open_folder_btn)
        button_layout.addWidget(self.copy_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.close_btn)

        layout.addLayout(button_layout)

    def _load_gif(self):
        """Carga y muestra el GIF."""
        try:
            if not Path(self.gif_path).exists():
                self.logger.error(f"Archivo no encontrado: {self.gif_path}")
                self.gif_label.setText("[ERROR] Error: Archivo no encontrado")
                return

            # Cargar GIF animado
            self.movie = QMovie(self.gif_path)

            if not self.movie.isValid():
                self.logger.error(f"GIF inválido: {self.gif_path}")
                self.gif_label.setText("[ERROR] Error: GIF inválido")
                return

            # Escalar GIF si es muy grande
            size = self.movie.scaledSize()
            max_size = 600

            if size.width() > max_size or size.height() > max_size:
                if size.width() > size.height():
                    new_width = max_size
                    new_height = int(size.height() * (max_size / size.width()))
                else:
                    new_height = max_size
                    new_width = int(size.width() * (max_size / size.height()))

                from PySide6.QtCore import QSize
                self.movie.setScaledSize(QSize(new_width, new_height))

            self.gif_label.setMovie(self.movie)
            self.movie.start()

            # Actualizar info
            self._update_info()

            self.logger.info(f"Vista previa cargada: {self.gif_path}")

        except Exception as e:
            self.logger.log_error_with_context("carga de vista previa", e)
            self.gif_label.setText("[ERROR] Error al cargar GIF")

    def _update_info(self):
        """Actualiza la información del archivo."""
        try:
            file_path = Path(self.gif_path)
            file_size = file_path.stat().st_size

            # Convertir a MB
            size_mb = file_size / (1024 * 1024)

            # Obtener dimensiones
            if hasattr(self, 'movie'):
                size = self.movie.scaledSize()
                dimensions = f"{size.width()}×{size.height()}"
            else:
                dimensions = "?"

            info_text = f"{dimensions} • {size_mb:.2f} MB"
            self.info_label.setText(info_text)

        except Exception as e:
            self.logger.log_error_with_context("actualización de info", e)

    def _open_folder(self):
        """Abre la carpeta que contiene el archivo."""
        try:
            folder_path = Path(self.gif_path).parent

            # Abrir explorador de archivos
            if os.name == 'nt':  # Windows
                os.startfile(folder_path)
            else:
                subprocess.Popen(['xdg-open', str(folder_path)])

            self.logger.info(f"Carpeta abierta: {folder_path}")

        except Exception as e:
            self.logger.log_error_with_context("apertura de carpeta", e)

    def _copy_to_clipboard(self):
        """Copia el archivo al portapapeles."""
        try:
            from PySide6.QtGui import QClipboard
            from PySide6.QtWidgets import QApplication
            from PySide6.QtCore import QUrl, QMimeData

            clipboard = QApplication.clipboard()
            mime_data = QMimeData()

            # Agregar URL del archivo
            url = QUrl.fromLocalFile(self.gif_path)
            mime_data.setUrls([url])

            clipboard.setMimeData(mime_data)

            self.logger.log_clipboard_copy(self.gif_path)

            # Feedback visual
            original_text = self.copy_btn.text()
            self.copy_btn.setText("✓ Copiado")
            self.copy_btn.setEnabled(False)

            # Restaurar después de 2 segundos
            QTimer.singleShot(2000, lambda: (
                self.copy_btn.setText(original_text),
                self.copy_btn.setEnabled(True)
            ))

        except Exception as e:
            self.logger.log_error_with_context("copia al portapapeles", e)

    def closeEvent(self, event):
        """
        Maneja el cierre de la ventana.

        Args:
            event: Evento de cierre
        """
        # Detener el GIF
        if hasattr(self, 'movie'):
            self.movie.stop()

        super().closeEvent(event)


class GIFThumbnail(QWidget):
    """Widget de miniatura de GIF para historial."""

    def __init__(self, gif_path: str, parent=None):
        """
        Inicializa la miniatura.

        Args:
            gif_path: Ruta al GIF
            parent: Widget padre
        """
        super().__init__(parent)

        self.gif_path = gif_path
        self.logger = get_logger()

        self.setFixedSize(120, 120)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self._setup_ui()
        self._load_thumbnail()

    def _setup_ui(self):
        """Configura la UI de la miniatura."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)

        # Label para la miniatura
        self.thumb_label = QLabel()
        self.thumb_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.thumb_label.setScaledContents(True)
        self.thumb_label.setFixedSize(110, 90)
        layout.addWidget(self.thumb_label)

        # Nombre del archivo
        file_name = Path(self.gif_path).name
        if len(file_name) > 15:
            file_name = file_name[:12] + "..."

        name_label = QLabel(file_name)
        name_label.setObjectName("secondaryLabel")
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(name_label)

    def _load_thumbnail(self):
        """Carga la miniatura del GIF."""
        try:
            if not Path(self.gif_path).exists():
                self.thumb_label.setText("[ERROR]")
                return

            # Cargar primer frame como miniatura
            movie = QMovie(self.gif_path)

            if movie.isValid():
                movie.jumpToFrame(0)
                pixmap = movie.currentPixmap()

                # Escalar a tamaño de miniatura
                scaled_pixmap = pixmap.scaled(
                    110, 90,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )

                self.thumb_label.setPixmap(scaled_pixmap)
            else:
                self.thumb_label.setText("[ERROR]")

        except Exception as e:
            self.logger.log_error_with_context("carga de miniatura", e)
            self.thumb_label.setText("[ERROR]")

    def mousePressEvent(self, event):
        """
        Maneja el clic en la miniatura.

        Args:
            event: Evento del mouse
        """
        if event.button() == Qt.MouseButton.LeftButton:
            self.show_preview()

    def show_preview(self):
        """Muestra la ventana de vista previa."""
        try:
            preview = PreviewWindow(self.gif_path, self)
            preview.exec()
        except Exception as e:
            self.logger.log_error_with_context("mostrar vista previa", e)

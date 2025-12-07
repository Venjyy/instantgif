"""
Selector visual de región de pantalla para InstantGIF.
Permite al usuario seleccionar un área rectangular de la pantalla.
"""

from PySide6.QtWidgets import QWidget, QApplication
from PySide6.QtCore import Qt, QRect, QPoint, Signal
from PySide6.QtGui import QPainter, QColor, QPen, QScreen
from typing import Optional, Tuple
from core.logger import get_logger


class RegionSelector(QWidget):
    """Widget para selección visual de región de pantalla."""

    # Señal emitida cuando se completa la selección
    region_selected = Signal(tuple)  # (x, y, width, height)
    selection_cancelled = Signal()

    def __init__(self, accent_color: str = "#2196F3"):
        """
        Inicializa el selector de región.

        Args:
            accent_color: Color del borde de selección
        """
        super().__init__()

        self.logger = get_logger()
        self.accent_color = accent_color

        # Estado de selección
        self.selecting = False
        self.start_pos: Optional[QPoint] = None
        self.current_pos: Optional[QPoint] = None
        self.selected_region: Optional[QRect] = None

        # Configuración de ventana
        self._setup_window()

    def _setup_window(self):
        """Configura la ventana de selección."""
        # Hacer ventana fullscreen y transparente
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        # Atributos de ventana
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        # Cursor de selección
        self.setCursor(Qt.CursorShape.CrossCursor)

        # Capturar screenshot del escritorio para fondo
        self._capture_desktop()

    def _capture_desktop(self):
        """Captura una imagen del escritorio para mostrar como fondo."""
        try:
            # Obtener todas las pantallas
            screens = QApplication.screens()

            if not screens:
                self.logger.error("No se encontraron pantallas")
                return

            # Por ahora usamos la pantalla principal
            # TODO: Soporte multi-monitor
            primary_screen = QApplication.primaryScreen()

            if primary_screen:
                self.desktop_pixmap = primary_screen.grabWindow(0)

                # Ajustar tamaño de ventana al escritorio
                geometry = primary_screen.geometry()
                self.setGeometry(geometry)

        except Exception as e:
            self.logger.log_error_with_context("captura de escritorio", e)

    def showFullScreen(self):
        """Muestra el selector en pantalla completa."""
        super().showFullScreen()
        self.logger.info("Selector de región activado")

    def paintEvent(self, event):
        """
        Dibuja el selector de región.

        Args:
            event: Evento de pintura
        """
        painter = QPainter(self)

        # Dibujar fondo (screenshot del escritorio)
        if hasattr(self, 'desktop_pixmap'):
            painter.drawPixmap(0, 0, self.desktop_pixmap)

        # Dibujar overlay oscuro
        overlay_color = QColor(0, 0, 0, 150)
        painter.fillRect(self.rect(), overlay_color)

        # Si hay selección activa, dibujarla
        if self.start_pos and self.current_pos:
            selection_rect = self._get_selection_rect()

            # Limpiar área seleccionada (mostrar desktop original)
            if hasattr(self, 'desktop_pixmap'):
                painter.setCompositionMode(
                    QPainter.CompositionMode.CompositionMode_Source
                )
                painter.drawPixmap(
                    selection_rect,
                    self.desktop_pixmap,
                    selection_rect
                )
                painter.setCompositionMode(
                    QPainter.CompositionMode.CompositionMode_SourceOver
                )

            # Dibujar borde de selección
            pen = QPen(QColor(self.accent_color), 3, Qt.PenStyle.SolidLine)
            painter.setPen(pen)
            painter.drawRect(selection_rect)

            # Dibujar dimensiones
            self._draw_dimensions(painter, selection_rect)

    def _get_selection_rect(self) -> QRect:
        """
        Obtiene el rectángulo de selección actual.

        Returns:
            QRect con la región seleccionada
        """
        if not self.start_pos or not self.current_pos:
            return QRect()

        return QRect(self.start_pos, self.current_pos).normalized()

    def _draw_dimensions(self, painter: QPainter, rect: QRect):
        """
        Dibuja las dimensiones del área seleccionada.

        Args:
            painter: QPainter
            rect: Rectángulo de selección
        """
        if rect.width() < 1 or rect.height() < 1:
            return

        # Texto con dimensiones
        text = f"{rect.width()} × {rect.height()}"

        # Configurar fuente
        font = painter.font()
        font.setPointSize(14)
        font.setBold(True)
        painter.setFont(font)

        # Calcular posición del texto
        metrics = painter.fontMetrics()
        text_width = metrics.horizontalAdvance(text)
        text_height = metrics.height()

        # Posicionar arriba del área seleccionada
        text_x = rect.x() + (rect.width() - text_width) // 2
        text_y = rect.y() - 10

        # Ajustar si está muy arriba
        if text_y < text_height:
            text_y = rect.y() + text_height + 5

        # Dibujar fondo del texto
        bg_rect = QRect(
            text_x - 5,
            text_y - text_height,
            text_width + 10,
            text_height + 5
        )
        painter.fillRect(bg_rect, QColor(0, 0, 0, 180))

        # Dibujar texto
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(text_x, text_y, text)

    def mousePressEvent(self, event):
        """
        Maneja el clic del mouse.

        Args:
            event: Evento del mouse
        """
        if event.button() == Qt.MouseButton.LeftButton:
            self.selecting = True
            self.start_pos = event.pos()
            self.current_pos = event.pos()
            self.update()

        elif event.button() == Qt.MouseButton.RightButton:
            # Cancelar selección
            self.cancel_selection()

    def mouseMoveEvent(self, event):
        """
        Maneja el movimiento del mouse.

        Args:
            event: Evento del mouse
        """
        if self.selecting:
            self.current_pos = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        """
        Maneja la liberación del mouse.

        Args:
            event: Evento del mouse
        """
        if event.button() == Qt.MouseButton.LeftButton and self.selecting:
            self.selecting = False
            self.current_pos = event.pos()

            # Obtener región seleccionada
            rect = self._get_selection_rect()

            # Validar tamaño mínimo (al menos 10x10 píxeles)
            if rect.width() >= 10 and rect.height() >= 10:
                self.selected_region = rect
                region_tuple = (
                    rect.x(),
                    rect.y(),
                    rect.width(),
                    rect.height()
                )

                self.logger.info(
                    f"Región seleccionada: {rect.width()}x{rect.height()} "
                    f"en ({rect.x()}, {rect.y()})"
                )

                # Emitir señal y cerrar
                self.region_selected.emit(region_tuple)
                self.close()
            else:
                # Región muy pequeña, ignorar
                self.start_pos = None
                self.current_pos = None
                self.update()

    def keyPressEvent(self, event):
        """
        Maneja las teclas presionadas.

        Args:
            event: Evento de teclado
        """
        if event.key() == Qt.Key.Key_Escape:
            self.cancel_selection()

    def cancel_selection(self):
        """Cancela la selección y cierra el selector."""
        self.logger.info("Selección de región cancelada")
        self.selection_cancelled.emit()
        self.close()

    def get_selected_region(self) -> Optional[Tuple[int, int, int, int]]:
        """
        Obtiene la región seleccionada.

        Returns:
            Tupla (x, y, width, height) o None
        """
        if self.selected_region:
            rect = self.selected_region
            return (rect.x(), rect.y(), rect.width(), rect.height())
        return None

    def set_accent_color(self, color: str):
        """
        Cambia el color del borde de selección.

        Args:
            color: Color en formato hex (#RRGGBB)
        """
        self.accent_color = color
        self.update()


def select_screen_region(accent_color: str = "#2196F3") -> Optional[Tuple[int, int, int, int]]:
    """
    Función de conveniencia para seleccionar una región de pantalla.

    Args:
        accent_color: Color del borde de selección

    Returns:
        Tupla (x, y, width, height) o None si se canceló
    """
    from PySide6.QtCore import QEventLoop

    selector = RegionSelector(accent_color)

    # Variable para almacenar el resultado
    result = [None]

    def on_selected(region):
        result[0] = region

    selector.region_selected.connect(on_selected)
    selector.showFullScreen()

    # Esperar a que se cierre el selector
    loop = QEventLoop()
    selector.destroyed.connect(loop.quit)
    loop.exec()

    return result[0]

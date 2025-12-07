"""
Sistema completo de estilos y temas para InstantGIF.
Incluye temas claro/oscuro, 5 colores accent, tamaños de fuente y estilos de bordes.
"""

from typing import Dict, Any


class StyleManager:
    """Gestor centralizado de estilos y temas."""

    # Colores base para tema claro
    LIGHT_THEME = {
        "background": "#f5f5f5",
        "surface": "#ffffff",
        "text_primary": "#212121",
        "text_secondary": "#757575",
        "border": "#e0e0e0",
        "hover": "#f0f0f0",
        "disabled": "#bdbdbd"
    }

    # Colores base para tema oscuro
    DARK_THEME = {
        "background": "#1e1e1e",
        "surface": "#2d2d2d",
        "text_primary": "#e0e0e0",
        "text_secondary": "#a0a0a0",
        "border": "#3d3d3d",
        "hover": "#3a3a3a",
        "disabled": "#505050"
    }

    # Colores accent disponibles
    ACCENT_COLORS = {
        "blue": {
            "primary": "#2196F3",
            "light": "#64B5F6",
            "dark": "#1976D2",
            "contrast": "#ffffff"
        },
        "green": {
            "primary": "#4CAF50",
            "light": "#81C784",
            "dark": "#388E3C",
            "contrast": "#ffffff"
        },
        "purple": {
            "primary": "#9C27B0",
            "light": "#BA68C8",
            "dark": "#7B1FA2",
            "contrast": "#ffffff"
        },
        "orange": {
            "primary": "#FF9800",
            "light": "#FFB74D",
            "dark": "#F57C00",
            "contrast": "#000000"
        },
        "red": {
            "primary": "#F44336",
            "light": "#E57373",
            "dark": "#D32F2F",
            "contrast": "#ffffff"
        }
    }

    # Tamaños de fuente
    FONT_SIZES = {
        "small": {
            "base": 11,
            "title": 14,
            "subtitle": 12,
            "button": 11,
            "label": 10
        },
        "normal": {
            "base": 13,
            "title": 16,
            "subtitle": 14,
            "button": 13,
            "label": 12
        },
        "large": {
            "base": 15,
            "title": 18,
            "subtitle": 16,
            "button": 15,
            "label": 14
        }
    }

    # Radios de bordes
    BORDER_STYLES = {
        "square": 0,
        "rounded": 8
    }

    def __init__(self, theme: str = "dark", accent: str = "blue",
                 font_size: str = "normal", border_style: str = "rounded"):
        """
        Inicializa el gestor de estilos.

        Args:
            theme: Tema base ('light' o 'dark')
            accent: Color accent ('blue', 'green', 'purple', 'orange', 'red')
            font_size: Tamaño de fuente ('small', 'normal', 'large')
            border_style: Estilo de bordes ('square', 'rounded')
        """
        self.theme = theme
        self.accent = accent
        self.font_size = font_size
        self.border_style = border_style

    def get_theme_colors(self) -> Dict[str, str]:
        """Obtiene los colores del tema actual."""
        return self.LIGHT_THEME if self.theme == "light" else self.DARK_THEME

    def get_accent_colors(self) -> Dict[str, str]:
        """Obtiene los colores accent actuales."""
        return self.ACCENT_COLORS.get(self.accent, self.ACCENT_COLORS["blue"])

    def get_font_sizes(self) -> Dict[str, int]:
        """Obtiene los tamaños de fuente actuales."""
        return self.FONT_SIZES.get(self.font_size, self.FONT_SIZES["normal"])

    def get_border_radius(self) -> int:
        """Obtiene el radio de borde actual."""
        return self.BORDER_STYLES.get(self.border_style, self.BORDER_STYLES["rounded"])

    def get_stylesheet(self) -> str:
        """
        Genera el stylesheet completo de Qt para la aplicación.

        Returns:
            String con el stylesheet CSS de Qt
        """
        theme = self.get_theme_colors()
        accent = self.get_accent_colors()
        fonts = self.get_font_sizes()
        radius = self.get_border_radius()

        return f"""
            /* ===== GLOBAL STYLES ===== */
            * {{
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: {fonts['base']}pt;
            }}
            
            QMainWindow, QDialog, QWidget {{
                background-color: {theme['background']};
                color: {theme['text_primary']};
            }}
            
            /* ===== BUTTONS ===== */
            QPushButton {{
                background-color: {accent['primary']};
                color: {accent['contrast']};
                border: none;
                border-radius: {radius}px;
                padding: 8px 16px;
                font-size: {fonts['button']}pt;
                font-weight: bold;
            }}
            
            QPushButton:hover {{
                background-color: {accent['light']};
            }}
            
            QPushButton:pressed {{
                background-color: {accent['dark']};
            }}
            
            QPushButton:disabled {{
                background-color: {theme['disabled']};
                color: {theme['text_secondary']};
            }}
            
            QPushButton#secondaryButton {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {theme['border']};
            }}
            
            QPushButton#secondaryButton:hover {{
                background-color: {theme['hover']};
                border-color: {accent['primary']};
            }}
            
            QPushButton#dangerButton {{
                background-color: #f44336;
                color: white;
            }}
            
            QPushButton#dangerButton:hover {{
                background-color: #e57373;
            }}
            
            /* ===== LINE EDIT ===== */
            QLineEdit, QSpinBox, QDoubleSpinBox {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
                padding: 8px;
                selection-background-color: {accent['primary']};
            }}
            
            QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
                border-color: {accent['primary']};
            }}
            
            /* ===== COMBO BOX ===== */
            QComboBox {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
                padding: 8px;
                min-width: 150px;
            }}
            
            QComboBox:hover {{
                border-color: {accent['light']};
            }}
            
            QComboBox:focus {{
                border-color: {accent['primary']};
            }}
            
            QComboBox::drop-down {{
                border: none;
                width: 30px;
            }}
            
            QComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid {theme['text_primary']};
                margin-right: 10px;
            }}
            
            QComboBox QAbstractItemView {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {accent['primary']};
                selection-background-color: {accent['primary']};
                selection-color: {accent['contrast']};
                border-radius: {radius}px;
            }}
            
            /* ===== LABELS ===== */
            QLabel {{
                color: {theme['text_primary']};
                font-size: {fonts['label']}pt;
            }}
            
            QLabel#titleLabel {{
                font-size: {fonts['title']}pt;
                font-weight: bold;
                color: {accent['primary']};
            }}
            
            QLabel#subtitleLabel {{
                font-size: {fonts['subtitle']}pt;
                font-weight: 600;
                color: {theme['text_primary']};
            }}
            
            QLabel#secondaryLabel {{
                color: {theme['text_secondary']};
            }}
            
            /* ===== PROGRESS BAR ===== */
            QProgressBar {{
                background-color: {theme['surface']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
                text-align: center;
                color: {theme['text_primary']};
                height: 25px;
            }}
            
            QProgressBar::chunk {{
                background-color: {accent['primary']};
                border-radius: {max(0, radius-2)}px;
            }}
            
            /* ===== GROUP BOX ===== */
            QGroupBox {{
                background-color: {theme['surface']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
                margin-top: 12px;
                padding-top: 12px;
                font-weight: bold;
            }}
            
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 10px;
                padding: 0 5px;
                color: {accent['primary']};
            }}
            
            /* ===== SCROLL BAR ===== */
            QScrollBar:vertical {{
                background-color: {theme['background']};
                width: 12px;
                border-radius: {radius}px;
            }}
            
            QScrollBar::handle:vertical {{
                background-color: {accent['primary']};
                border-radius: {radius}px;
                min-height: 30px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background-color: {accent['light']};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            
            QScrollBar:horizontal {{
                background-color: {theme['background']};
                height: 12px;
                border-radius: {radius}px;
            }}
            
            QScrollBar::handle:horizontal {{
                background-color: {accent['primary']};
                border-radius: {radius}px;
                min-width: 30px;
            }}
            
            QScrollBar::handle:horizontal:hover {{
                background-color: {accent['light']};
            }}
            
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
                width: 0px;
            }}
            
            /* ===== LIST WIDGET ===== */
            QListWidget {{
                background-color: {theme['surface']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
                color: {theme['text_primary']};
                padding: 5px;
            }}
            
            QListWidget::item {{
                padding: 8px;
                border-radius: {max(0, radius-2)}px;
            }}
            
            QListWidget::item:hover {{
                background-color: {theme['hover']};
            }}
            
            QListWidget::item:selected {{
                background-color: {accent['primary']};
                color: {accent['contrast']};
            }}
            
            /* ===== SLIDER ===== */
            QSlider::groove:horizontal {{
                background-color: {theme['border']};
                height: 6px;
                border-radius: 3px;
            }}
            
            QSlider::handle:horizontal {{
                background-color: {accent['primary']};
                width: 18px;
                height: 18px;
                margin: -6px 0;
                border-radius: 9px;
            }}
            
            QSlider::handle:horizontal:hover {{
                background-color: {accent['light']};
            }}
            
            /* ===== CHECK BOX ===== */
            QCheckBox {{
                color: {theme['text_primary']};
                spacing: 8px;
            }}
            
            QCheckBox::indicator {{
                width: 20px;
                height: 20px;
                border: 2px solid {theme['border']};
                border-radius: {max(0, radius-4)}px;
                background-color: {theme['surface']};
            }}
            
            QCheckBox::indicator:hover {{
                border-color: {accent['primary']};
            }}
            
            QCheckBox::indicator:checked {{
                background-color: {accent['primary']};
                border-color: {accent['primary']};
                image: none;
            }}
            
            /* ===== RADIO BUTTON ===== */
            QRadioButton {{
                color: {theme['text_primary']};
                spacing: 8px;
            }}
            
            QRadioButton::indicator {{
                width: 20px;
                height: 20px;
                border: 2px solid {theme['border']};
                border-radius: 10px;
                background-color: {theme['surface']};
            }}
            
            QRadioButton::indicator:hover {{
                border-color: {accent['primary']};
            }}
            
            QRadioButton::indicator:checked {{
                background-color: {accent['primary']};
                border-color: {accent['primary']};
            }}
            
            /* ===== TAB WIDGET ===== */
            QTabWidget::pane {{
                background-color: {theme['surface']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
            }}
            
            QTabBar::tab {{
                background-color: {theme['background']};
                color: {theme['text_secondary']};
                border: 2px solid {theme['border']};
                border-bottom: none;
                border-top-left-radius: {radius}px;
                border-top-right-radius: {radius}px;
                padding: 8px 16px;
                margin-right: 2px;
            }}
            
            QTabBar::tab:hover {{
                background-color: {theme['hover']};
                color: {theme['text_primary']};
            }}
            
            QTabBar::tab:selected {{
                background-color: {theme['surface']};
                color: {accent['primary']};
                border-bottom: 2px solid {accent['primary']};
            }}
            
            /* ===== TOOLTIPS ===== */
            QToolTip {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {accent['primary']};
                border-radius: {radius}px;
                padding: 5px;
            }}
            
            /* ===== MENU BAR ===== */
            QMenuBar {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border-bottom: 1px solid {theme['border']};
            }}
            
            QMenuBar::item {{
                background-color: transparent;
                padding: 8px 12px;
            }}
            
            QMenuBar::item:selected {{
                background-color: {accent['primary']};
                color: {accent['contrast']};
            }}
            
            QMenu {{
                background-color: {theme['surface']};
                color: {theme['text_primary']};
                border: 2px solid {theme['border']};
                border-radius: {radius}px;
            }}
            
            QMenu::item {{
                padding: 8px 25px;
            }}
            
            QMenu::item:selected {{
                background-color: {accent['primary']};
                color: {accent['contrast']};
            }}
            
            /* ===== STATUS BAR ===== */
            QStatusBar {{
                background-color: {theme['surface']};
                color: {theme['text_secondary']};
                border-top: 1px solid {theme['border']};
            }}
        """

    def get_overlay_style(self) -> Dict[str, Any]:
        """
        Obtiene el estilo para el overlay de selección de región.

        Returns:
            Diccionario con colores y opacidad
        """
        accent = self.get_accent_colors()
        return {
            "border_color": accent['primary'],
            "fill_color": accent['primary'],
            "border_width": 3,
            "opacity": 0.3
        }

    def get_animation_duration(self, animations_enabled: bool = True) -> int:
        """
        Obtiene la duración de las animaciones.

        Args:
            animations_enabled: Si las animaciones están habilitadas

        Returns:
            Duración en milisegundos
        """
        return 300 if animations_enabled else 0


def create_fade_animation(widget, start: float, end: float, duration: int):
    """
    Crea una animación de fade para un widget.

    Args:
        widget: Widget de Qt
        start: Opacidad inicial (0.0 a 1.0)
        end: Opacidad final (0.0 a 1.0)
        duration: Duración en milisegundos
    """
    from PySide6.QtCore import QPropertyAnimation, QEasingCurve
    from PySide6.QtWidgets import QGraphicsOpacityEffect

    effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(effect)

    animation = QPropertyAnimation(effect, b"opacity")
    animation.setDuration(duration)
    animation.setStartValue(start)
    animation.setEndValue(end)
    animation.setEasingCurve(QEasingCurve.Type.InOutQuad)

    return animation

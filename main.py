"""
Punto de entrada de InstantGIF.
Inicializa la aplicación y muestra la ventana principal.
"""

import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from ui.main_window import MainWindow
from core.logger import init_logger


def main():
    """Función principal de la aplicación."""

    # Inicializar logger
    logger = init_logger()
    logger.info("=" * 80)
    logger.info("InstantGIF v1.0 - Iniciando aplicación")
    logger.info("=" * 80)

    # Configurar atributos de la aplicación
    QApplication.setApplicationName("InstantGIF")
    QApplication.setOrganizationName("InstantGIF")
    QApplication.setApplicationVersion("1.0.0")

    # Habilitar high DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    # Crear aplicación Qt
    app = QApplication(sys.argv)

    # Configurar estilo base
    app.setStyle("Fusion")

    try:
        # Crear y mostrar ventana principal
        window = MainWindow()
        window.show()

        logger.info("Ventana principal mostrada")

        # Ejecutar loop de eventos
        exit_code = app.exec()

        logger.info(f"Aplicación cerrada con código: {exit_code}")
        return exit_code

    except Exception as e:
        logger.exception(f"Error crítico en la aplicación: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

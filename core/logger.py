"""
Sistema de logging para InstantGIF.
Registra eventos, errores y actividad de la aplicación.
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional


class Logger:
    """Gestor de logging de la aplicación."""

    def __init__(self, log_dir: str = "logs", log_file: str = "logs.txt"):
        """
        Inicializa el sistema de logging.

        Args:
            log_dir: Directorio para almacenar logs
            log_file: Nombre del archivo de log
        """
        self.log_dir = Path(log_dir)
        self.log_file = self.log_dir / log_file

        # Crear directorio si no existe
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # Configurar logging
        self._setup_logging()

    def _setup_logging(self):
        """Configura el sistema de logging."""
        # Formato del log
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        date_format = '%Y-%m-%d %H:%M:%S'

        # Configurar root logger
        logging.basicConfig(
            level=logging.INFO,
            format=log_format,
            datefmt=date_format,
            handlers=[
                # Handler para archivo
                logging.FileHandler(
                    self.log_file,
                    encoding='utf-8',
                    mode='a'
                ),
                # Handler para consola
                logging.StreamHandler(sys.stdout)
            ]
        )

        # Logger específico de la aplicación
        self.logger = logging.getLogger('InstantGIF')
        self.logger.setLevel(logging.INFO)

        # Agregar separador al inicio de cada sesión
        self._log_session_start()

    def _log_session_start(self):
        """Registra el inicio de una nueva sesión."""
        separator = "=" * 80
        self.logger.info(separator)
        self.logger.info(
            f"Nueva sesión iniciada - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info(separator)

    def info(self, message: str):
        """
        Registra un mensaje informativo.

        Args:
            message: Mensaje a registrar
        """
        self.logger.info(message)

    def debug(self, message: str):
        """
        Registra un mensaje de debug.

        Args:
            message: Mensaje a registrar
        """
        self.logger.debug(message)

    def warning(self, message: str):
        """
        Registra una advertencia.

        Args:
            message: Mensaje a registrar
        """
        self.logger.warning(message)

    def error(self, message: str, exc_info: bool = False):
        """
        Registra un error.

        Args:
            message: Mensaje a registrar
            exc_info: Si incluir información de excepción
        """
        self.logger.error(message, exc_info=exc_info)

    def critical(self, message: str, exc_info: bool = False):
        """
        Registra un error crítico.

        Args:
            message: Mensaje a registrar
            exc_info: Si incluir información de excepción
        """
        self.logger.critical(message, exc_info=exc_info)

    def exception(self, message: str):
        """
        Registra una excepción con traceback completo.

        Args:
            message: Mensaje a registrar
        """
        self.logger.exception(message)

    # Métodos específicos para eventos de la aplicación

    def log_app_start(self):
        """Registra el inicio de la aplicación."""
        self.info("Aplicación InstantGIF iniciada")

    def log_app_close(self):
        """Registra el cierre de la aplicación."""
        self.info("Aplicación InstantGIF cerrada")

    def log_recording_start(self, region: tuple, duration: int, fps: int):
        """
        Registra el inicio de una grabación.

        Args:
            region: Región a grabar (x, y, width, height)
            duration: Duración en segundos
            fps: Frames por segundo
        """
        self.info(
            f"Grabación iniciada - Región: {region}, "
            f"Duración: {duration}s, FPS: {fps}"
        )

    def log_recording_complete(self, frame_count: int, output_file: str):
        """
        Registra la finalización de una grabación.

        Args:
            frame_count: Número de frames capturados
            output_file: Archivo de salida
        """
        self.info(
            f"Grabación completada - Frames: {frame_count}, "
            f"Archivo: {output_file}"
        )

    def log_recording_cancelled(self):
        """Registra la cancelación de una grabación."""
        self.warning("Grabación cancelada por el usuario")

    def log_gif_creation_start(self, frame_count: int, output_format: str):
        """
        Registra el inicio de creación de GIF/MP4.

        Args:
            frame_count: Número de frames
            output_format: Formato de salida (gif o mp4)
        """
        self.info(
            f"Creando {output_format.upper()} - Frames: {frame_count}"
        )

    def log_gif_creation_complete(self, output_file: str, file_size: int):
        """
        Registra la finalización de creación de GIF/MP4.

        Args:
            output_file: Archivo de salida
            file_size: Tamaño del archivo en bytes
        """
        size_mb = file_size / (1024 * 1024)
        self.info(
            f"Archivo creado exitosamente - {output_file} "
            f"({size_mb:.2f} MB)"
        )

    def log_hotkey_registered(self, hotkey: str):
        """
        Registra el registro de una hotkey.

        Args:
            hotkey: Hotkey registrada
        """
        self.info(f"Hotkey registrada: {hotkey}")

    def log_hotkey_triggered(self, hotkey: str):
        """
        Registra la activación de una hotkey.

        Args:
            hotkey: Hotkey activada
        """
        self.info(f"Hotkey activada: {hotkey}")

    def log_settings_changed(self, setting: str, old_value: any, new_value: any):
        """
        Registra un cambio en la configuración.

        Args:
            setting: Configuración cambiada
            old_value: Valor anterior
            new_value: Valor nuevo
        """
        self.info(
            f"Configuración cambiada - {setting}: "
            f"{old_value} -> {new_value}"
        )

    def log_theme_changed(self, theme: str, accent: str):
        """
        Registra un cambio de tema.

        Args:
            theme: Tema aplicado
            accent: Color accent
        """
        self.info(f"Tema cambiado - Tema: {theme}, Accent: {accent}")

    def log_error_with_context(self, operation: str, error: Exception):
        """
        Registra un error con contexto de la operación.

        Args:
            operation: Operación que falló
            error: Excepción capturada
        """
        self.error(
            f"Error en {operation}: {type(error).__name__} - {str(error)}",
            exc_info=True
        )

    def log_clipboard_copy(self, file_path: str):
        """
        Registra la copia de un archivo al portapapeles.

        Args:
            file_path: Ruta del archivo copiado
        """
        self.info(f"Archivo copiado al portapapeles: {file_path}")

    def log_file_deleted(self, file_path: str):
        """
        Registra la eliminación de un archivo.

        Args:
            file_path: Ruta del archivo eliminado
        """
        self.info(f"Archivo eliminado: {file_path}")

    def get_log_file_path(self) -> str:
        """
        Obtiene la ruta completa del archivo de log.

        Returns:
            Ruta del archivo de log
        """
        return str(self.log_file.absolute())

    def get_log_size(self) -> int:
        """
        Obtiene el tamaño del archivo de log en bytes.

        Returns:
            Tamaño en bytes
        """
        if self.log_file.exists():
            return self.log_file.stat().st_size
        return 0

    def clear_logs(self) -> bool:
        """
        Limpia el archivo de logs.

        Returns:
            True si se limpió correctamente
        """
        try:
            with open(self.log_file, 'w', encoding='utf-8') as f:
                f.write("")
            self._log_session_start()
            self.info("Logs limpiados")
            return True
        except IOError as e:
            self.error(f"Error limpiando logs: {e}")
            return False

    def rotate_logs(self, max_size_mb: float = 10):
        """
        Rota el archivo de logs si excede el tamaño máximo.

        Args:
            max_size_mb: Tamaño máximo en MB
        """
        max_size_bytes = max_size_mb * 1024 * 1024

        if self.get_log_size() > max_size_bytes:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = self.log_dir / f"logs_backup_{timestamp}.txt"

            try:
                self.log_file.rename(backup_file)
                self._log_session_start()
                self.info(f"Logs rotados. Backup: {backup_file}")
            except IOError as e:
                self.error(f"Error rotando logs: {e}")


# Instancia global del logger
_global_logger: Optional[Logger] = None


def get_logger() -> Logger:
    """
    Obtiene la instancia global del logger.

    Returns:
        Instancia del logger
    """
    global _global_logger
    if _global_logger is None:
        _global_logger = Logger()
    return _global_logger


def init_logger(log_dir: str = "logs", log_file: str = "logs.txt") -> Logger:
    """
    Inicializa el logger global con parámetros personalizados.

    Args:
        log_dir: Directorio de logs
        log_file: Nombre del archivo de log

    Returns:
        Instancia del logger
    """
    global _global_logger
    _global_logger = Logger(log_dir, log_file)
    return _global_logger

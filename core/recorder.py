"""
Sistema de grabación de pantalla para InstantGIF.
Captura frames de una región específica de la pantalla usando multihilo.
"""

import mss
import time
from PIL import Image
from typing import Optional, Tuple, List, Callable
from threading import Thread, Event
from datetime import datetime
from core.logger import get_logger


class ScreenRecorder:
    """Grabador de pantalla con captura de región."""

    def __init__(self):
        """Inicializa el grabador de pantalla."""
        self.logger = get_logger()
        self.recording = False
        self.paused = False
        self.frames: List[Image.Image] = []
        self.recording_thread: Optional[Thread] = None
        self.stop_event = Event()

        # Callbacks
        self.on_frame_captured: Optional[Callable] = None
        self.on_recording_complete: Optional[Callable] = None
        # (current, total)
        self.on_progress: Optional[Callable[[int, int]]] = None

    def start_recording(
        self,
        region: Tuple[int, int, int, int],
        duration: float,
        fps: int = 30
    ) -> bool:
        """
        Inicia la grabación de una región de pantalla.

        Args:
            region: Tupla (x, y, width, height) de la región a grabar
            duration: Duración en segundos
            fps: Frames por segundo

        Returns:
            True si se inició correctamente
        """
        if self.recording:
            self.logger.warning("Ya hay una grabación en curso")
            return False

        try:
            self.recording = True
            self.frames = []
            self.stop_event.clear()

            self.logger.log_recording_start(region, int(duration), fps)

            # Iniciar grabación en hilo separado
            self.recording_thread = Thread(
                target=self._recording_loop,
                args=(region, duration, fps),
                daemon=True
            )
            self.recording_thread.start()

            return True

        except Exception as e:
            self.logger.log_error_with_context("inicio de grabación", e)
            self.recording = False
            return False

    def _recording_loop(
        self,
        region: Tuple[int, int, int, int],
        duration: float,
        fps: int
    ):
        """
        Loop de grabación que captura frames.

        Args:
            region: Región a grabar
            duration: Duración en segundos
            fps: Frames por segundo
        """
        try:
            x, y, width, height = region

            # Configurar región para mss
            monitor = {
                "top": y,
                "left": x,
                "width": width,
                "height": height
            }

            # Calcular intervalo entre frames
            frame_interval = 1.0 / fps
            total_frames = int(duration * fps)

            start_time = time.time()
            frame_count = 0

            with mss.mss() as sct:
                while frame_count < total_frames and not self.stop_event.is_set():
                    # Tiempo esperado para este frame
                    expected_time = start_time + (frame_count * frame_interval)
                    current_time = time.time()

                    # Esperar si vamos muy rápido
                    if current_time < expected_time:
                        time.sleep(expected_time - current_time)

                    # Capturar frame
                    screenshot = sct.grab(monitor)
                    frame = Image.frombytes(
                        'RGB',
                        (screenshot.width, screenshot.height),
                        screenshot.rgb
                    )

                    self.frames.append(frame)
                    frame_count += 1

                    # Callback de progreso
                    if self.on_progress:
                        self.on_progress(frame_count, total_frames)

                    # Callback por frame
                    if self.on_frame_captured:
                        self.on_frame_captured(frame_count)

            # Grabación completada
            self.recording = False

            if not self.stop_event.is_set():
                self.logger.info(
                    f"Grabación completada: {frame_count} frames capturados"
                )

                if self.on_recording_complete:
                    self.on_recording_complete(self.frames)
            else:
                self.logger.log_recording_cancelled()
                self.frames = []

        except Exception as e:
            self.logger.log_error_with_context("loop de grabación", e)
            self.recording = False
            self.frames = []

    def stop_recording(self):
        """Detiene la grabación actual."""
        if self.recording:
            self.stop_event.set()
            if self.recording_thread:
                self.recording_thread.join(timeout=2.0)
            self.recording = False
            self.logger.info("Grabación detenida")

    def pause_recording(self):
        """Pausa la grabación actual."""
        if self.recording and not self.paused:
            self.paused = True
            self.logger.info("Grabación pausada")

    def resume_recording(self):
        """Reanuda la grabación pausada."""
        if self.recording and self.paused:
            self.paused = False
            self.logger.info("Grabación reanudada")

    def is_recording(self) -> bool:
        """
        Verifica si hay una grabación en curso.

        Returns:
            True si está grabando
        """
        return self.recording

    def get_frames(self) -> List[Image.Image]:
        """
        Obtiene los frames capturados.

        Returns:
            Lista de frames (PIL Images)
        """
        return self.frames.copy()

    def get_frame_count(self) -> int:
        """
        Obtiene el número de frames capturados.

        Returns:
            Número de frames
        """
        return len(self.frames)

    def clear_frames(self):
        """Limpia los frames capturados de la memoria."""
        self.frames = []
        self.logger.info("Frames limpiados de memoria")

    def get_estimated_memory_usage(self) -> float:
        """
        Estima el uso de memoria de los frames capturados.

        Returns:
            Memoria estimada en MB
        """
        if not self.frames:
            return 0.0

        # Estimar basado en dimensiones del primer frame
        first_frame = self.frames[0]
        width, height = first_frame.size

        # Bytes por frame (RGB = 3 bytes por pixel)
        bytes_per_frame = width * height * 3
        total_bytes = bytes_per_frame * len(self.frames)

        return total_bytes / (1024 * 1024)  # Convertir a MB

    @staticmethod
    def validate_region(region: Tuple[int, int, int, int]) -> bool:
        """
        Valida que una región sea válida.

        Args:
            region: Tupla (x, y, width, height)

        Returns:
            True si es válida
        """
        try:
            x, y, width, height = region

            # Valores deben ser positivos
            if width <= 0 or height <= 0:
                return False

            # Tamaño mínimo razonable
            if width < 10 or height < 10:
                return False

            # Tamaño máximo razonable (8K)
            if width > 7680 or height > 4320:
                return False

            return True

        except (ValueError, TypeError):
            return False

    @staticmethod
    def get_monitor_info() -> List[dict]:
        """
        Obtiene información de todos los monitores.

        Returns:
            Lista de diccionarios con info de cada monitor
        """
        monitors = []

        try:
            with mss.mss() as sct:
                for i, monitor in enumerate(sct.monitors[1:], 1):
                    monitors.append({
                        'id': i,
                        'left': monitor['left'],
                        'top': monitor['top'],
                        'width': monitor['width'],
                        'height': monitor['height']
                    })
        except Exception as e:
            logger = get_logger()
            logger.log_error_with_context("obtención de info de monitores", e)

        return monitors

    @staticmethod
    def capture_screenshot(
        region: Optional[Tuple[int, int, int, int]] = None
    ) -> Optional[Image.Image]:
        """
        Captura un screenshot de una región o pantalla completa.

        Args:
            region: Región a capturar o None para pantalla completa

        Returns:
            PIL Image o None en caso de error
        """
        try:
            with mss.mss() as sct:
                if region:
                    x, y, width, height = region
                    monitor = {
                        "top": y,
                        "left": x,
                        "width": width,
                        "height": height
                    }
                else:
                    # Pantalla completa (monitor 1)
                    monitor = sct.monitors[1]

                screenshot = sct.grab(monitor)
                return Image.frombytes(
                    'RGB',
                    (screenshot.width, screenshot.height),
                    screenshot.rgb
                )

        except Exception as e:
            logger = get_logger()
            logger.log_error_with_context("captura de screenshot", e)
            return None


class RecordingSession:
    """Representa una sesión de grabación con metadatos."""

    def __init__(
        self,
        region: Tuple[int, int, int, int],
        duration: float,
        fps: int,
        output_format: str = "gif"
    ):
        """
        Inicializa una sesión de grabación.

        Args:
            region: Región grabada
            duration: Duración configurada
            fps: FPS configurado
            output_format: Formato de salida
        """
        self.region = region
        self.duration = duration
        self.fps = fps
        self.output_format = output_format
        self.timestamp = datetime.now()
        self.frames: List[Image.Image] = []
        self.output_file: Optional[str] = None
        self.file_size: Optional[int] = None

    def get_timestamp_string(self) -> str:
        """
        Obtiene el timestamp formateado.

        Returns:
            String con formato YYYYMMDD_HHMMSS
        """
        return self.timestamp.strftime("%Y%m%d_%H%M%S")

    def get_filename(self) -> str:
        """
        Genera un nombre de archivo para esta sesión.

        Returns:
            Nombre de archivo con timestamp
        """
        width, height = self.region[2], self.region[3]
        timestamp = self.get_timestamp_string()
        return f"instantgif_{width}x{height}_{timestamp}.{self.output_format}"

    def get_duration_actual(self) -> float:
        """
        Obtiene la duración real basada en frames capturados.

        Returns:
            Duración en segundos
        """
        if not self.frames:
            return 0.0
        return len(self.frames) / self.fps

    def get_info(self) -> dict:
        """
        Obtiene información de la sesión.

        Returns:
            Diccionario con información
        """
        return {
            'region': self.region,
            'duration_configured': self.duration,
            'duration_actual': self.get_duration_actual(),
            'fps': self.fps,
            'frame_count': len(self.frames),
            'output_format': self.output_format,
            'timestamp': self.timestamp.isoformat(),
            'output_file': self.output_file,
            'file_size': self.file_size
        }

"""
Constructor de GIF y MP4 para InstantGIF.
Convierte frames capturados en archivos GIF animados o videos MP4.
"""

import os
from pathlib import Path
from typing import List, Optional, Callable
from PIL import Image
import imageio
from threading import Thread
from core.logger import get_logger


class GIFBuilder:
    """Constructor de GIF y MP4 desde frames."""

    def __init__(self):
        """Inicializa el constructor de GIF."""
        self.logger = get_logger()
        self.building = False
        self.build_thread: Optional[Thread] = None

        # Callbacks
        self.on_progress: Optional[Callable[[int, int]]] = None
        self.on_complete: Optional[Callable[[str, int]]] = None
        self.on_error: Optional[Callable[[str]]] = None

    def create_gif(
        self,
        frames: List[Image.Image],
        output_path: str,
        fps: int = 30,
        optimize: bool = True,
        quality: int = 80
    ) -> bool:
        """
        Crea un GIF animado desde frames.

        Args:
            frames: Lista de frames (PIL Images)
            output_path: Ruta de salida del GIF
            fps: Frames por segundo
            optimize: Si optimizar el GIF
            quality: Calidad (1-100, solo si optimize=True)

        Returns:
            True si se creó correctamente
        """
        if not frames:
            self.logger.error("No hay frames para crear GIF")
            return False

        if self.building:
            self.logger.warning("Ya hay una construcción en curso")
            return False

        try:
            self.building = True
            self.logger.log_gif_creation_start(len(frames), "gif")

            # Crear en hilo separado
            self.build_thread = Thread(
                target=self._create_gif_thread,
                args=(frames, output_path, fps, optimize, quality),
                daemon=True
            )
            self.build_thread.start()

            return True

        except Exception as e:
            self.logger.log_error_with_context("inicio de creación de GIF", e)
            self.building = False
            return False

    def _create_gif_thread(
        self,
        frames: List[Image.Image],
        output_path: str,
        fps: int,
        optimize: bool,
        quality: int
    ):
        """
        Thread que crea el GIF.

        Args:
            frames: Frames a procesar
            output_path: Ruta de salida
            fps: FPS
            optimize: Si optimizar
            quality: Calidad
        """
        try:
            # Asegurar que el directorio existe
            output_dir = Path(output_path).parent
            output_dir.mkdir(parents=True, exist_ok=True)

            # Calcular duración de cada frame en milisegundos
            duration = int(1000 / fps)

            # Procesar frames
            processed_frames = []
            total = len(frames)

            for i, frame in enumerate(frames):
                # Convertir a RGB si es necesario
                if frame.mode != 'RGB':
                    frame = frame.convert('RGB')

                # Convertir a palette mode para GIF si se optimiza
                if optimize:
                    # Reducir colores para optimizar tamaño
                    frame = frame.convert(
                        'P', palette=Image.ADAPTIVE, colors=256)

                processed_frames.append(frame)

                # Callback de progreso
                if self.on_progress:
                    self.on_progress(i + 1, total)

            # Guardar GIF
            processed_frames[0].save(
                output_path,
                format='GIF',
                save_all=True,
                append_images=processed_frames[1:],
                duration=duration,
                loop=0,  # Loop infinito
                optimize=optimize
            )

            # Obtener tamaño del archivo
            file_size = os.path.getsize(output_path)

            self.logger.log_gif_creation_complete(output_path, file_size)
            self.building = False

            # Callback de completado
            if self.on_complete:
                self.on_complete(output_path, file_size)

        except Exception as e:
            self.logger.log_error_with_context("creación de GIF", e)
            self.building = False

            if self.on_error:
                self.on_error(str(e))

    def create_mp4(
        self,
        frames: List[Image.Image],
        output_path: str,
        fps: int = 30,
        quality: int = 8
    ) -> bool:
        """
        Crea un video MP4 desde frames.

        Args:
            frames: Lista de frames (PIL Images)
            output_path: Ruta de salida del MP4
            fps: Frames por segundo
            quality: Calidad (1-10, donde 10 es mejor)

        Returns:
            True si se creó correctamente
        """
        if not frames:
            self.logger.error("No hay frames para crear MP4")
            return False

        if self.building:
            self.logger.warning("Ya hay una construcción en curso")
            return False

        try:
            self.building = True
            self.logger.log_gif_creation_start(len(frames), "mp4")

            # Crear en hilo separado
            self.build_thread = Thread(
                target=self._create_mp4_thread,
                args=(frames, output_path, fps, quality),
                daemon=True
            )
            self.build_thread.start()

            return True

        except Exception as e:
            self.logger.log_error_with_context("inicio de creación de MP4", e)
            self.building = False
            return False

    def _create_mp4_thread(
        self,
        frames: List[Image.Image],
        output_path: str,
        fps: int,
        quality: int
    ):
        """
        Thread que crea el MP4.

        Args:
            frames: Frames a procesar
            output_path: Ruta de salida
            fps: FPS
            quality: Calidad
        """
        try:
            # Asegurar que el directorio existe
            output_dir = Path(output_path).parent
            output_dir.mkdir(parents=True, exist_ok=True)

            # Preparar writer
            writer = imageio.get_writer(
                output_path,
                fps=fps,
                quality=quality,
                codec='libx264',
                pixelformat='yuv420p'
            )

            total = len(frames)

            for i, frame in enumerate(frames):
                # Convertir a array numpy
                import numpy as np
                frame_array = np.array(frame)

                # Escribir frame
                writer.append_data(frame_array)

                # Callback de progreso
                if self.on_progress:
                    self.on_progress(i + 1, total)

            writer.close()

            # Obtener tamaño del archivo
            file_size = os.path.getsize(output_path)

            self.logger.log_gif_creation_complete(output_path, file_size)
            self.building = False

            # Callback de completado
            if self.on_complete:
                self.on_complete(output_path, file_size)

        except Exception as e:
            self.logger.log_error_with_context("creación de MP4", e)
            self.building = False

            if self.on_error:
                self.on_error(str(e))

    def create_file(
        self,
        frames: List[Image.Image],
        output_path: str,
        fps: int = 30,
        output_format: str = "gif",
        **kwargs
    ) -> bool:
        """
        Crea un archivo (GIF o MP4) automáticamente según el formato.

        Args:
            frames: Frames a procesar
            output_path: Ruta de salida
            fps: FPS
            output_format: 'gif' o 'mp4'
            **kwargs: Argumentos adicionales según el formato

        Returns:
            True si se creó correctamente
        """
        if output_format.lower() == "gif":
            optimize = kwargs.get('optimize', True)
            quality = kwargs.get('quality', 80)
            return self.create_gif(frames, output_path, fps, optimize, quality)

        elif output_format.lower() == "mp4":
            quality = kwargs.get('quality', 8)
            return self.create_mp4(frames, output_path, fps, quality)

        else:
            self.logger.error(f"Formato no soportado: {output_format}")
            return False

    def is_building(self) -> bool:
        """
        Verifica si hay una construcción en curso.

        Returns:
            True si está construyendo
        """
        return self.building

    def wait_for_completion(self, timeout: Optional[float] = None):
        """
        Espera a que termine la construcción actual.

        Args:
            timeout: Timeout en segundos (None = sin límite)
        """
        if self.build_thread and self.build_thread.is_alive():
            self.build_thread.join(timeout=timeout)

    @staticmethod
    def estimate_gif_size(
        frame_count: int,
        width: int,
        height: int,
        optimize: bool = True
    ) -> float:
        """
        Estima el tamaño de un GIF.

        Args:
            frame_count: Número de frames
            width: Ancho en píxeles
            height: Alto en píxeles
            optimize: Si se optimizará

        Returns:
            Tamaño estimado en MB
        """
        # Bytes por pixel (estimado)
        if optimize:
            bytes_per_pixel = 0.5  # Con optimización
        else:
            bytes_per_pixel = 1.5  # Sin optimización

        total_pixels = width * height * frame_count
        total_bytes = total_pixels * bytes_per_pixel

        return total_bytes / (1024 * 1024)

    @staticmethod
    def estimate_mp4_size(
        duration: float,
        width: int,
        height: int,
        quality: int = 8
    ) -> float:
        """
        Estima el tamaño de un MP4.

        Args:
            duration: Duración en segundos
            width: Ancho en píxeles
            height: Alto en píxeles
            quality: Calidad (1-10)

        Returns:
            Tamaño estimado en MB
        """
        # Bitrate aproximado basado en calidad y resolución
        pixels = width * height

        if quality >= 8:
            bitrate_factor = 0.15
        elif quality >= 5:
            bitrate_factor = 0.10
        else:
            bitrate_factor = 0.05

        # Bitrate en bits por segundo
        bitrate = pixels * bitrate_factor

        # Tamaño total en bytes
        total_bytes = (bitrate * duration) / 8

        return total_bytes / (1024 * 1024)

    @staticmethod
    def optimize_frames(
        frames: List[Image.Image],
        max_width: Optional[int] = None,
        max_height: Optional[int] = None
    ) -> List[Image.Image]:
        """
        Optimiza frames reduciendo resolución si es necesario.

        Args:
            frames: Frames originales
            max_width: Ancho máximo
            max_height: Alto máximo

        Returns:
            Lista de frames optimizados
        """
        if not frames:
            return []

        optimized = []

        for frame in frames:
            width, height = frame.size

            # Calcular nueva resolución si excede límites
            if max_width and width > max_width:
                ratio = max_width / width
                new_width = max_width
                new_height = int(height * ratio)
                frame = frame.resize((new_width, new_height), Image.LANCZOS)

            if max_height and frame.size[1] > max_height:
                ratio = max_height / frame.size[1]
                new_height = max_height
                new_width = int(frame.size[0] * ratio)
                frame = frame.resize((new_width, new_height), Image.LANCZOS)

            optimized.append(frame)

        return optimized

    @staticmethod
    def get_supported_formats() -> List[str]:
        """
        Obtiene los formatos de salida soportados.

        Returns:
            Lista de formatos
        """
        return ['gif', 'mp4']

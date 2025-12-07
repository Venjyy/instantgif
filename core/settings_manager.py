"""
Gestor de configuración para InstantGIF.
Maneja la persistencia de preferencias del usuario en config.json.
"""

import json
import os
from typing import Any, Dict, Optional
from pathlib import Path


class SettingsManager:
    """Gestor de configuración de la aplicación."""

    DEFAULT_CONFIG = {
        "recording": {
            "duration": 5,
            "fps": 30,
            "output_format": "gif",
            "output_folder": "output"
        },
        "hotkeys": {
            "start_selection": "f9"
        },
        "ui": {
            "theme": "dark",
            "accent_color": "blue",
            "font_size": "normal",
            "border_style": "rounded",
            "animations_enabled": True
        },
        "audio": {
            "sound_on_completion": True
        },
        "clipboard": {
            "auto_copy": False
        }
    }

    def __init__(self, config_path: str = "config.json"):
        """
        Inicializa el gestor de configuración.

        Args:
            config_path: Ruta al archivo de configuración
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """
        Carga la configuración desde el archivo.
        Si no existe, crea uno con valores por defecto.

        Returns:
            Diccionario con la configuración
        """
        if not self.config_path.exists():
            self._save_config(self.DEFAULT_CONFIG)
            return self.DEFAULT_CONFIG.copy()

        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)

            # Combinar con defaults para asegurar que existan todas las claves
            merged_config = self._merge_with_defaults(config)
            return merged_config

        except (json.JSONDecodeError, IOError) as e:
            print(f"Error cargando configuración: {e}")
            return self.DEFAULT_CONFIG.copy()

    def _merge_with_defaults(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Combina la configuración cargada con los valores por defecto.

        Args:
            config: Configuración cargada

        Returns:
            Configuración combinada
        """
        merged = self.DEFAULT_CONFIG.copy()

        for section, values in config.items():
            if section in merged and isinstance(values, dict):
                merged[section].update(values)
            else:
                merged[section] = values

        return merged

    def _save_config(self, config: Dict[str, Any]) -> bool:
        """
        Guarda la configuración en el archivo.

        Args:
            config: Configuración a guardar

        Returns:
            True si se guardó correctamente
        """
        try:
            # Crear directorio si no existe
            self.config_path.parent.mkdir(parents=True, exist_ok=True)

            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)

            return True

        except IOError as e:
            print(f"Error guardando configuración: {e}")
            return False

    def get(self, section: str, key: str, default: Any = None) -> Any:
        """
        Obtiene un valor de configuración.

        Args:
            section: Sección de la configuración
            key: Clave dentro de la sección
            default: Valor por defecto si no existe

        Returns:
            Valor de la configuración
        """
        return self.config.get(section, {}).get(key, default)

    def set(self, section: str, key: str, value: Any) -> bool:
        """
        Establece un valor de configuración.

        Args:
            section: Sección de la configuración
            key: Clave dentro de la sección
            value: Valor a establecer

        Returns:
            True si se guardó correctamente
        """
        if section not in self.config:
            self.config[section] = {}

        self.config[section][key] = value
        return self._save_config(self.config)

    def get_section(self, section: str) -> Dict[str, Any]:
        """
        Obtiene una sección completa de configuración.

        Args:
            section: Nombre de la sección

        Returns:
            Diccionario con la sección
        """
        return self.config.get(section, {}).copy()

    def set_section(self, section: str, values: Dict[str, Any]) -> bool:
        """
        Establece una sección completa de configuración.

        Args:
            section: Nombre de la sección
            values: Valores de la sección

        Returns:
            True si se guardó correctamente
        """
        self.config[section] = values
        return self._save_config(self.config)

    def reset_to_defaults(self) -> bool:
        """
        Restablece la configuración a valores por defecto.

        Returns:
            True si se guardó correctamente
        """
        self.config = self.DEFAULT_CONFIG.copy()
        return self._save_config(self.config)

    def reset_section(self, section: str) -> bool:
        """
        Restablece una sección a valores por defecto.

        Args:
            section: Nombre de la sección

        Returns:
            True si se guardó correctamente
        """
        if section in self.DEFAULT_CONFIG:
            self.config[section] = self.DEFAULT_CONFIG[section].copy()
            return self._save_config(self.config)
        return False

    # Métodos de conveniencia para configuraciones comunes

    def get_recording_duration(self) -> int:
        """Obtiene la duración de grabación en segundos."""
        return self.get("recording", "duration", 5)

    def set_recording_duration(self, duration: int) -> bool:
        """Establece la duración de grabación."""
        return self.set("recording", "duration", duration)

    def get_fps(self) -> int:
        """Obtiene los frames por segundo."""
        return self.get("recording", "fps", 30)

    def set_fps(self, fps: int) -> bool:
        """Establece los frames por segundo."""
        return self.set("recording", "fps", fps)

    def get_output_format(self) -> str:
        """Obtiene el formato de salida (gif o mp4)."""
        return self.get("recording", "output_format", "gif")

    def set_output_format(self, format: str) -> bool:
        """Establece el formato de salida."""
        if format in ["gif", "mp4"]:
            return self.set("recording", "output_format", format)
        return False

    def get_output_folder(self) -> str:
        """Obtiene la carpeta de salida."""
        folder = self.get("recording", "output_folder", "output")
        # Asegurar que la carpeta existe
        Path(folder).mkdir(parents=True, exist_ok=True)
        return folder

    def set_output_folder(self, folder: str) -> bool:
        """Establece la carpeta de salida."""
        return self.set("recording", "output_folder", folder)

    def get_hotkey(self) -> str:
        """Obtiene la hotkey para iniciar selección."""
        return self.get("hotkeys", "start_selection", "f9")

    def set_hotkey(self, hotkey: str) -> bool:
        """Establece la hotkey para iniciar selección."""
        return self.set("hotkeys", "start_selection", hotkey.lower())

    def get_theme(self) -> str:
        """Obtiene el tema actual (light o dark)."""
        return self.get("ui", "theme", "dark")

    def set_theme(self, theme: str) -> bool:
        """Establece el tema."""
        if theme in ["light", "dark"]:
            return self.set("ui", "theme", theme)
        return False

    def get_accent_color(self) -> str:
        """Obtiene el color accent actual."""
        return self.get("ui", "accent_color", "blue")

    def set_accent_color(self, color: str) -> bool:
        """Establece el color accent."""
        valid_colors = ["blue", "green", "purple", "orange", "red"]
        if color in valid_colors:
            return self.set("ui", "accent_color", color)
        return False

    def get_font_size(self) -> str:
        """Obtiene el tamaño de fuente."""
        return self.get("ui", "font_size", "normal")

    def set_font_size(self, size: str) -> bool:
        """Establece el tamaño de fuente."""
        if size in ["small", "normal", "large"]:
            return self.set("ui", "font_size", size)
        return False

    def get_border_style(self) -> str:
        """Obtiene el estilo de bordes."""
        return self.get("ui", "border_style", "rounded")

    def set_border_style(self, style: str) -> bool:
        """Establece el estilo de bordes."""
        if style in ["square", "rounded"]:
            return self.set("ui", "border_style", style)
        return False

    def get_animations_enabled(self) -> bool:
        """Obtiene si las animaciones están habilitadas."""
        return self.get("ui", "animations_enabled", True)

    def set_animations_enabled(self, enabled: bool) -> bool:
        """Establece si las animaciones están habilitadas."""
        return self.set("ui", "animations_enabled", enabled)

    def get_sound_on_completion(self) -> bool:
        """Obtiene si el sonido al completar está habilitado."""
        return self.get("audio", "sound_on_completion", True)

    def set_sound_on_completion(self, enabled: bool) -> bool:
        """Establece si el sonido al completar está habilitado."""
        return self.set("audio", "sound_on_completion", enabled)

    def get_auto_copy(self) -> bool:
        """Obtiene si auto-copiar al portapapeles está habilitado."""
        return self.get("clipboard", "auto_copy", False)

    def set_auto_copy(self, enabled: bool) -> bool:
        """Establece si auto-copiar al portapapeles está habilitado."""
        return self.set("clipboard", "auto_copy", enabled)

    def export_config(self, filepath: str) -> bool:
        """
        Exporta la configuración actual a un archivo.

        Args:
            filepath: Ruta del archivo de destino

        Returns:
            True si se exportó correctamente
        """
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except IOError as e:
            print(f"Error exportando configuración: {e}")
            return False

    def import_config(self, filepath: str) -> bool:
        """
        Importa configuración desde un archivo.

        Args:
            filepath: Ruta del archivo de origen

        Returns:
            True si se importó correctamente
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                config = json.load(f)

            merged_config = self._merge_with_defaults(config)
            self.config = merged_config
            return self._save_config(self.config)

        except (json.JSONDecodeError, IOError) as e:
            print(f"Error importando configuración: {e}")
            return False

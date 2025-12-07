"""
Sistema de hotkeys globales para InstantGIF.
Maneja el registro y detección de teclas de acceso rápido.
"""

import keyboard
from typing import Callable, Optional, Dict
from core.logger import get_logger


class HotkeyManager:
    """Gestor de hotkeys globales."""

    def __init__(self):
        """Inicializa el gestor de hotkeys."""
        self.logger = get_logger()
        self.registered_hotkeys: Dict[str, Callable] = {}
        self.active = False

    def register_hotkey(self, hotkey: str, callback: Callable) -> bool:
        """
        Registra una hotkey global.

        Args:
            hotkey: Combinación de teclas (ej: 'f9', 'ctrl+shift+s')
            callback: Función a ejecutar cuando se presiona la hotkey

        Returns:
            True si se registró correctamente
        """
        try:
            # Limpiar hotkey existente si hay
            if hotkey in self.registered_hotkeys:
                self.unregister_hotkey(hotkey)

            # Registrar nueva hotkey
            keyboard.add_hotkey(hotkey, callback, suppress=False)
            self.registered_hotkeys[hotkey] = callback
            self.active = True

            self.logger.log_hotkey_registered(hotkey)
            return True

        except Exception as e:
            self.logger.log_error_with_context(
                f"registro de hotkey '{hotkey}'", e
            )
            return False

    def unregister_hotkey(self, hotkey: str) -> bool:
        """
        Des-registra una hotkey.

        Args:
            hotkey: Hotkey a remover

        Returns:
            True si se removió correctamente
        """
        try:
            if hotkey in self.registered_hotkeys:
                keyboard.remove_hotkey(hotkey)
                del self.registered_hotkeys[hotkey]
                self.logger.info(f"Hotkey removida: {hotkey}")

                # Desactivar si no hay más hotkeys
                if not self.registered_hotkeys:
                    self.active = False

                return True
            return False

        except Exception as e:
            self.logger.log_error_with_context(
                f"remoción de hotkey '{hotkey}'", e
            )
            return False

    def unregister_all(self):
        """Des-registra todas las hotkeys."""
        hotkeys = list(self.registered_hotkeys.keys())
        for hotkey in hotkeys:
            self.unregister_hotkey(hotkey)

        self.logger.info("Todas las hotkeys removidas")

    def change_hotkey(self, old_hotkey: str, new_hotkey: str,
                      callback: Callable) -> bool:
        """
        Cambia una hotkey existente.

        Args:
            old_hotkey: Hotkey actual
            new_hotkey: Nueva hotkey
            callback: Callback a mantener

        Returns:
            True si se cambió correctamente
        """
        self.unregister_hotkey(old_hotkey)
        return self.register_hotkey(new_hotkey, callback)

    def is_hotkey_available(self, hotkey: str) -> bool:
        """
        Verifica si una hotkey está disponible (no registrada).

        Args:
            hotkey: Hotkey a verificar

        Returns:
            True si está disponible
        """
        return hotkey not in self.registered_hotkeys

    def get_registered_hotkeys(self) -> list:
        """
        Obtiene la lista de hotkeys registradas.

        Returns:
            Lista de strings con las hotkeys
        """
        return list(self.registered_hotkeys.keys())

    @staticmethod
    def is_valid_hotkey(hotkey: str) -> bool:
        """
        Valida si una combinación de teclas es válida.

        Args:
            hotkey: Hotkey a validar

        Returns:
            True si es válida
        """
        try:
            # Intentar parsear la hotkey
            keyboard.parse_hotkey(hotkey)
            return True
        except:
            return False

    @staticmethod
    def normalize_hotkey(hotkey: str) -> str:
        """
        Normaliza una hotkey a formato estándar.

        Args:
            hotkey: Hotkey a normalizar

        Returns:
            Hotkey normalizada
        """
        try:
            # Parsear y volver a formatear
            return keyboard.normalize_name(hotkey)
        except:
            return hotkey.lower()

    @staticmethod
    def get_pressed_keys() -> list:
        """
        Obtiene las teclas actualmente presionadas.

        Returns:
            Lista de nombres de teclas
        """
        return keyboard.get_pressed_keys()

    def cleanup(self):
        """Limpia todos los recursos del gestor."""
        self.unregister_all()
        keyboard.unhook_all()
        self.active = False
        self.logger.info("HotkeyManager limpiado")


class HotkeyRecorder:
    """Grabador de hotkeys para configuración interactiva."""

    def __init__(self):
        """Inicializa el grabador de hotkeys."""
        self.recording = False
        self.recorded_keys = []
        self.callback: Optional[Callable] = None

    def start_recording(self, callback: Callable):
        """
        Inicia la grabación de una combinación de teclas.

        Args:
            callback: Función a llamar cuando se complete la grabación
        """
        if self.recording:
            return

        self.recording = True
        self.recorded_keys = []
        self.callback = callback

        # Hook para capturar teclas
        keyboard.hook(self._on_key_event)

    def stop_recording(self) -> Optional[str]:
        """
        Detiene la grabación y retorna la hotkey capturada.

        Returns:
            String con la hotkey grabada o None
        """
        if not self.recording:
            return None

        self.recording = False
        keyboard.unhook_all()

        # Formatear hotkey
        if self.recorded_keys:
            hotkey = '+'.join(self.recorded_keys)
            if self.callback:
                self.callback(hotkey)
            return hotkey

        return None

    def _on_key_event(self, event):
        """
        Callback interno para eventos de teclado.

        Args:
            event: Evento de teclado de keyboard library
        """
        if not self.recording:
            return

        if event.event_type == 'down':
            key_name = event.name

            # Normalizar nombres de teclas especiales
            key_name = self._normalize_key_name(key_name)

            # Agregar solo si no está ya
            if key_name not in self.recorded_keys:
                self.recorded_keys.append(key_name)

    @staticmethod
    def _normalize_key_name(key: str) -> str:
        """
        Normaliza el nombre de una tecla.

        Args:
            key: Nombre de la tecla

        Returns:
            Nombre normalizado
        """
        # Mapeo de nombres especiales
        key_map = {
            'control': 'ctrl',
            'left control': 'ctrl',
            'right control': 'ctrl',
            'left shift': 'shift',
            'right shift': 'shift',
            'left alt': 'alt',
            'right alt': 'alt',
            'left windows': 'win',
            'right windows': 'win',
        }

        return key_map.get(key.lower(), key.lower())

    def cancel_recording(self):
        """Cancela la grabación actual."""
        self.recording = False
        self.recorded_keys = []
        keyboard.unhook_all()


# Utilidades para teclas comunes

COMMON_HOTKEYS = {
    'F9': 'f9',
    'F10': 'f10',
    'F11': 'f11',
    'F12': 'f12',
    'Ctrl+Shift+R': 'ctrl+shift+r',
    'Ctrl+Shift+S': 'ctrl+shift+s',
    'Ctrl+Alt+R': 'ctrl+alt+r',
    'Alt+Shift+R': 'alt+shift+r',
}


def get_common_hotkeys() -> Dict[str, str]:
    """
    Obtiene un diccionario de hotkeys comunes.

    Returns:
        Diccionario {nombre_descriptivo: hotkey}
    """
    return COMMON_HOTKEYS.copy()


def format_hotkey_display(hotkey: str) -> str:
    """
    Formatea una hotkey para mostrar al usuario.

    Args:
        hotkey: Hotkey en formato interno

    Returns:
        String formateado para mostrar
    """
    # Capitalizar y reemplazar símbolos
    parts = hotkey.split('+')
    formatted_parts = []

    for part in parts:
        if part == 'ctrl':
            formatted_parts.append('Ctrl')
        elif part == 'alt':
            formatted_parts.append('Alt')
        elif part == 'shift':
            formatted_parts.append('Shift')
        elif part == 'win':
            formatted_parts.append('Win')
        else:
            formatted_parts.append(part.upper())

    return ' + '.join(formatted_parts)

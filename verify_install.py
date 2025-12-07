"""
Script de verificación de instalación para InstantGIF.
Verifica que todas las dependencias estén instaladas correctamente.
"""

import sys


def check_python_version():
    """Verifica la versión de Python."""
    print("Verificando Python...")
    version = sys.version_info

    if version.major >= 3 and version.minor >= 8:
        print(
            f"   [OK] Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(
            f"   [ERROR] Python {version.major}.{version.minor}.{version.micro} (se requiere 3.8+)")
        return False


def check_dependencies():
    """Verifica que todas las dependencias estén instaladas."""
    print("\nVerificando dependencias...")

    dependencies = {
        'PySide6': 'PySide6',
        'mss': 'mss',
        'Pillow': 'PIL',
        'imageio': 'imageio',
        'imageio-ffmpeg': 'imageio_ffmpeg',
        'keyboard': 'keyboard',
        'pywin32': 'win32api'
    }

    all_ok = True

    for package_name, import_name in dependencies.items():
        try:
            __import__(import_name)
            print(f"   [OK] {package_name}")
        except ImportError:
            print(f"   [ERROR] {package_name} - NO INSTALADO")
            all_ok = False

    return all_ok


def check_folders():
    """Verifica que existan las carpetas necesarias."""
    print("\nVerificando estructura de carpetas...")

    from pathlib import Path

    folders = ['ui', 'core', 'assets', 'output', 'logs']
    all_ok = True

    for folder in folders:
        path = Path(folder)
        if path.exists() and path.is_dir():
            print(f"   [OK] {folder}/")
        else:
            print(f"   [ERROR] {folder}/ - NO EXISTE")
            all_ok = False

    return all_ok


def check_files():
    """Verifica que existan los archivos principales."""
    print("\nVerificando archivos principales...")

    from pathlib import Path

    files = [
        'main.py',
        'requirements.txt',
        'config.json',
        'README.md',
        'ui/main_window.py',
        'core/recorder.py'
    ]

    all_ok = True

    for file in files:
        path = Path(file)
        if path.exists() and path.is_file():
            print(f"   [OK] {file}")
        else:
            print(f"   [ERROR] {file} - NO EXISTE")
            all_ok = False

    return all_ok


def main():
    """Ejecuta todas las verificaciones."""
    print("=" * 60)
    print("VERIFICACION DE INSTALACION - InstantGIF")
    print("=" * 60)

    checks = [
        check_python_version(),
        check_dependencies(),
        check_folders(),
        check_files()
    ]

    print("\n" + "=" * 60)

    if all(checks):
        print("[OK] INSTALACION CORRECTA!")
        print("\nPuedes ejecutar InstantGIF con:")
        print("   python main.py")
        print("\nNOTA: Recuerda ejecutar como Administrador para hotkeys globales")
        return 0
    else:
        print("[ERROR] HAY PROBLEMAS EN LA INSTALACION")
        print("\nPor favor:")
        print("1. Instala las dependencias faltantes:")
        print("   pip install -r requirements.txt")
        print("\n2. Verifica que todos los archivos estén presentes")
        print("\n3. Si el problema persiste, consulta INSTALL.md")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n[!] Verificacion cancelada")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n[ERROR] Error durante la verificacion: {e}")
        sys.exit(1)

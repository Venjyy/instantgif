"""
Script de compilación automática para crear ejecutable de InstantGIF.
Ejecuta PyInstaller sin requerir interacción del usuario.
"""

import os
import sys
import subprocess
from pathlib import Path


def check_pyinstaller():
    """Verifica si PyInstaller está instalado."""
    try:
        import PyInstaller
        print("[OK] PyInstaller instalado")
        return True
    except ImportError:
        print("[ERROR] PyInstaller no esta instalado")
        print("Instalando PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
        return True


def build_exe():
    """Construye el ejecutable."""
    print("\n" + "=" * 60)
    print("COMPILANDO InstantGIF")
    print("=" * 60)
    
    # Opciones de PyInstaller
    options = [
        "main.py",
        "--name=InstantGIF",
        "--onefile",
        "--windowed",
        "--clean",
        "--add-data=config.json;.",
        # Incluir metadatos de paquetes para evitar errores de importlib.metadata
        "--copy-metadata=imageio",
        "--copy-metadata=imageio-ffmpeg",
        "--copy-metadata=Pillow",
        "--copy-metadata=PySide6",
        # Incluir módulos ocultos de imageio
        "--hidden-import=imageio.plugins",
        "--hidden-import=imageio.core.imopen",
        "--hidden-import=imageio_ffmpeg",
    ]
    
    # Agregar ícono si existe
    icon_path = Path("assets/icon.ico")
    if icon_path.exists():
        options.append(f"--icon={icon_path}")
        print(f"[OK] Usando icono: {icon_path}")
    else:
        print("[!] No se encontro icon.ico, usando icono por defecto")
    
    # Ejecutar PyInstaller
    cmd = [sys.executable, "-m", "PyInstaller"] + options
    
    try:
        print("\nEsto puede tardar varios minutos...")
        result = subprocess.run(cmd, check=True, capture_output=False)
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Error durante la compilacion: {e}")
        return False


def cleanup():
    """Limpia archivos temporales."""
    print("\nLimpiando archivos temporales...")
    
    import shutil
    
    dirs_to_remove = ["build"]
    files_to_remove = ["InstantGIF.spec"]
    
    for dir_name in dirs_to_remove:
        dir_path = Path(dir_name)
        if dir_path.exists():
            try:
                shutil.rmtree(dir_path)
                print(f"   Eliminado: {dir_name}/")
            except Exception as e:
                print(f"   [!] No se pudo eliminar {dir_name}: {e}")
    
    for file_name in files_to_remove:
        file_path = Path(file_name)
        if file_path.exists():
            try:
                file_path.unlink()
                print(f"   Eliminado: {file_name}")
            except Exception as e:
                print(f"   [!] No se pudo eliminar {file_name}: {e}")


def main():
    """Función principal."""
    print("=" * 60)
    print("COMPILADOR AUTOMATICO DE InstantGIF")
    print("=" * 60)
    
    # Verificar PyInstaller
    if not check_pyinstaller():
        return 1
    
    # Compilar
    if not build_exe():
        return 1
    
    # Limpiar
    cleanup()
    
    # Resultado
    exe_path = Path("dist/InstantGIF.exe")
    
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / (1024 * 1024)
        
        print("\n" + "=" * 60)
        print("[OK] COMPILACION EXITOSA!")
        print("=" * 60)
        print(f"\nEjecutable: {exe_path.absolute()}")
        print(f"Tamaño: {size_mb:.1f} MB")
        print("\nPuedes distribuir este archivo sin necesidad de Python")
        print("Los usuarios solo necesitan ejecutarlo en Windows")
        
        # Crear README para distribución
        readme_dist = Path("dist/README.txt")
        readme_dist.write_text("""InstantGIF v1.0
================

INSTRUCCIONES DE USO:

1. Ejecuta InstantGIF.exe
2. Presiona F9 para iniciar la seleccion de area
3. Arrastra para seleccionar la region a grabar
4. Espera a que termine la grabacion
5. Tu GIF estara en la carpeta donde ejecutaste el programa

NOTA: Es recomendable ejecutar como Administrador para que 
los atajos de teclado globales funcionen correctamente.

Para mas informacion visita:
https://github.com/Venjyy/InstantGIF
""", encoding='utf-8')
        
        print(f"\nREADME creado: {readme_dist}")
        
        return 0
    else:
        print("\n[ERROR] El ejecutable no fue creado")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n[!] Compilacion cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n[ERROR] Error inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

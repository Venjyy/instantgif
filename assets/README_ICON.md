# Ícono de InstantGIF

Este directorio debe contener el ícono de la aplicación.

## Para crear el ícono:

### Opción 1: Usar un generador online

1. Ve a https://favicon.io/favicon-generator/ o similar
2. Crea un ícono con el texto "IG" o un símbolo de cámara
3. Descarga como PNG (256x256 recomendado)
4. Guarda como `icon.png` en esta carpeta

### Opción 2: Usar GIMP/Photoshop

1. Crea una imagen de 256x256 píxeles
2. Diseña un ícono simple con:
   - Fondo con el color accent de tu preferencia
   - Un símbolo relacionado con grabación o GIF
   - Texto "IG" o similar
3. Exporta como PNG con transparencia

### Opción 3: Usar Python (PIL)

Ejecuta este script para generar un ícono básico:

```python
from PIL import Image, ImageDraw, ImageFont

# Crear imagen
img = Image.new('RGB', (256, 256), color='#2196F3')
draw = ImageDraw.Draw(img)

# Dibujar círculo
draw.ellipse([20, 20, 236, 236], fill='#1976D2')

# Añadir texto "IG"
try:
    font = ImageFont.truetype("arial.ttf", 120)
except:
    font = ImageFont.load_default()

draw.text((128, 128), "IG", fill='white', anchor='mm', font=font)

# Guardar
img.save('assets/icon.png')
print(" Ícono creado: assets/icon.png")
```

## Para PyInstaller (.exe)

Si quieres compilar a ejecutable, necesitas también un `.ico`:

### Convertir PNG a ICO:

**Online:**
- https://convertio.co/es/png-ico/
- Sube tu `icon.png`
- Descarga como `icon.ico`

**Con Python:**
```bash
pip install pillow
python -c "from PIL import Image; Image.open('assets/icon.png').save('assets/icon.ico')"
```

## Tamaños recomendados

- **PNG**: 256x256 (para la UI)
- **ICO**: Múltiples tamaños (16, 32, 48, 64, 128, 256)

## Placeholder actual

Mientras tanto, la aplicación funcionará sin ícono (usará el ícono por defecto del sistema).

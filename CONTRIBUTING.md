# Contribuir a InstantGIF

¡Gracias por tu interés en contribuir a InstantGIF! 

## � Formas de Contribuir

- Reportar bugs
- Sugerir nuevas funcionalidades
- � Mejorar la documentación
- Enviar código (bug fixes, nuevas features)
- � Traducir la aplicación
- Mejorar el diseño/UI

## Reportar Bugs

Si encuentras un bug, abre un [issue](https://github.com/tuusuario/instantgif/issues) con:

1. **Descripción clara** del problema
2. **Pasos para reproducir** el bug
3. **Comportamiento esperado** vs **comportamiento actual**
4. **Información del sistema**:
   - Versión de InstantGIF
   - Versión de Python
   - Sistema operativo (Windows 10/11)
   - Contenido relevante de `logs/logs.txt`
5. **Screenshots** si es aplicable

### Plantilla de Bug Report

```markdown
**Descripción**
Descripción clara del bug

**Para Reproducir**
1. Ir a '...'
2. Hacer clic en '...'
3. Ver error

**Comportamiento Esperado**
Lo que debería pasar

**Screenshots**
Si aplica

**Sistema:**
 - OS: [Windows 10/11]
 - Python: [3.x.x]
 - InstantGIF: [1.0.0]

**Log:**
Pegar contenido relevante de logs/logs.txt
```

## Sugerir Funcionalidades

Abre un [issue](https://github.com/tuusuario/instantgif/issues) con:

1. **Descripción** de la funcionalidad
2. **Caso de uso**: Por qué es útil
3. **Propuesta de implementación** (opcional)
4. **Mockups/ejemplos** (opcional)

## Contribuir Código

### Setup del Entorno de Desarrollo

1. **Fork el repositorio**

2. **Clonar tu fork**
   ```bash
   git clone https://github.com/TU_USUARIO/instantgif.git
   cd instantgif
   ```

3. **Crear entorno virtual**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

5. **Crear rama para tu feature**
   ```bash
   git checkout -b feature/mi-nueva-funcionalidad
   ```

### Estándares de Código

#### Estilo de Código

- **PEP 8**: Seguir las convenciones de Python
- **Type Hints**: Usar en todas las funciones
- **Docstrings**: Documentar todas las clases y funciones públicas

Ejemplo:

```python
def calcular_algo(x: int, y: int) -> int:
    """
    Calcula algo con dos números.
    
    Args:
        x: Primer número
        y: Segundo número
        
    Returns:
        Resultado del cálculo
    """
    return x + y
```

#### Estructura de Archivos

- **UI**: Todo lo relacionado con interfaz en `ui/`
- **Core**: Lógica de negocio en `core/`
- **Separación de responsabilidades**: Cada archivo una responsabilidad clara

#### Naming Conventions

- **Clases**: `PascalCase` (ej: `MainWindow`)
- **Funciones/métodos**: `snake_case` (ej: `start_recording`)
- **Constantes**: `UPPER_SNAKE_CASE` (ej: `DEFAULT_FPS`)
- **Privadas**: `_prefijo_underscore` (ej: `_internal_method`)

### Proceso de Pull Request

1. **Hacer commit de tus cambios**
   ```bash
   git add .
   git commit -m "feat: agregar funcionalidad X"
   ```

2. **Push a tu fork**
   ```bash
   git push origin feature/mi-nueva-funcionalidad
   ```

3. **Abrir Pull Request** en GitHub

4. **Descripción del PR** debe incluir:
   - Qué cambios incluye
   - Por qué son necesarios
   - Cómo probar los cambios
   - Referencias a issues relacionados

### Mensajes de Commit

Usar [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` Nueva funcionalidad
- `fix:` Corrección de bug
- `docs:` Cambios en documentación
- `style:` Cambios de formato (no afectan funcionalidad)
- `refactor:` Refactorización de código
- `test:` Agregar o modificar tests
- `chore:` Mantenimiento (dependencias, build, etc.)

Ejemplos:
```
feat: agregar soporte para tema personalizado
fix: corregir error al guardar configuración
docs: actualizar guía de instalación
```

## 🧪 Testing

Antes de enviar un PR:

1. **Probar manualmente** la funcionalidad
2. **Verificar** que no rompe funcionalidades existentes
3. **Revisar logs** para errores

### Checklist antes del PR

- [ ] El código funciona sin errores
- [ ] Seguí las convenciones de código
- [ ] Agregué docstrings a funciones nuevas
- [ ] Actualicé la documentación si es necesario
- [ ] Probé en Windows 10/11
- [ ] El código no genera warnings en los logs

## � Documentación

Si agregas una funcionalidad nueva:

1. **Actualizar README.md** si es relevante
2. **Actualizar USAGE.md** con instrucciones de uso
3. **Actualizar CHANGELOG.md** en la sección Unreleased
4. **Agregar docstrings** completas

## � Traducción

Actualmente, InstantGIF solo está en español. Si quieres contribuir con traducciones:

1. Abre un issue discutiendo la traducción
2. Propón un sistema de i18n (internacionalización)
3. Traduce strings de la interfaz

## Diseño y UI

Si quieres contribuir con mejoras visuales:

1. **Mantén consistencia** con el sistema de estilos actual
2. **Respeta los temas** claro/oscuro
3. **Asegura accesibilidad** (contraste, tamaños)
4. **Incluye screenshots** del antes/después

## Roadmap y Prioridades

### Alta Prioridad
- Soporte para Linux y macOS
- Multi-monitor completo
- Tests automatizados

### Media Prioridad
- Edición básica de GIFs
- Grabación de audio
- Modo portable

### Baja Prioridad
- Temas personalizados
- Plugins
- Integración cloud

## Preguntas

Si tienes dudas:

1. Revisa la [documentación](README.md)
2. Busca en [issues existentes](https://github.com/tuusuario/instantgif/issues)
3. Abre un issue con tu pregunta

## � Código de Conducta

- Se respetuoso y profesional
- Acepta críticas constructivas
- Enfócate en lo mejor para el proyecto
- Sé paciente con otros contribuyentes

## Reconocimientos

Todos los contribuyentes serán mencionados en el README.md y en los release notes.

---

**¡Gracias por hacer InstantGIF mejor!** 

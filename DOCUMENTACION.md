# Documentación - Juego de Adivinanzas Pro

## Índice
1. [Descripción general](#descripción-general)
2. [Estructura del proyecto](#estructura-del-proyecto)
3. [Requisitos y ejecución](#requisitos-y-ejecución)
4. [Arquitectura del código](#arquitectura-del-código)
5. [Archivos de datos](#archivos-de-datos)
6. [Flujo de la aplicación](#flujo-de-la-aplicación)
7. [Funciones principales](#funciones-principales)
8. [Buenas prácticas aplicadas](#buenas-prácticas-aplicadas)
9. [Trazabilidad de mejoras](#trazabilidad-de-mejoras)
10. [Reflexión: IA en el desarrollo](#reflexión-ia-en-el-desarrollo)

---

## Descripción general

**Adivinanzas Pro** es un juego interactivo de adivinanzas en español desarrollado en Python. Permite jugar con tres niveles de dificultad (Fácil, Medio, Difícil), añadir adivinanzas personalizadas, configurar tiempo e intentos, y registrar estadísticas.

### Características principales
- Interfaz gráfica con tkinter (sin dependencias externas)
- Timer configurable por adivinanza
- Normalización de respuestas (acepta con/sin acentos)
- Adivinanzas personalizadas persistentes en JSON
- Configuración de tiempo e intentos
- Estadísticas de partidas
- Modo mezcla (todas las adivinanzas)
- Cantidad configurable (5, 10, 15 o todas)

---

## Estructura del proyecto

```
Adivinanzas/
├── adivinanzas.py          # Versión consola (legacy)
├── adivinanzas_gui.py      # Aplicación principal con interfaz gráfica
├── README.md               # Guía rápida de uso
├── DOCUMENTACION.md        # Este archivo
├── requirements.txt        # Dependencias (vacío - usa stdlib)
├── adivinanzas_personalizadas.json   # Adivinanzas del usuario (generado)
├── config_adivinanzas.json           # Configuración (generado)
└── estadisticas_adivinanzas.json     # Estadísticas (generado)
```

---

## Requisitos y ejecución

### Requisitos
- **Python 3.7+** (tkinter incluido en la instalación estándar)
- No se requieren paquetes externos (`pip install`)

### Ejecución

```bash
# Versión gráfica (recomendada)
python adivinanzas_gui.py

# Versión consola
python adivinanzas.py
```

---

## Arquitectura del código

### `adivinanzas_gui.py`

#### Constantes y configuración
| Constante | Descripción |
|-----------|-------------|
| `ARCHIVO_ADIVINANZAS` | Nombre del archivo JSON para adivinanzas personalizadas |
| `ARCHIVO_CONFIG` | Nombre del archivo de configuración |
| `ARCHIVO_ESTADISTICAS` | Nombre del archivo de estadísticas |
| `TIEMPO_POR_ADIVINANZA` | Valor por defecto: 60 segundos |
| `INTENTOS_MAXIMOS` | Valor por defecto: 3 intentos |
| `NIVELES_BASE` | Diccionario con adivinanzas base por nivel |

#### Funciones de utilidad
| Función | Descripción |
|---------|-------------|
| `normalizar(texto)` | Elimina acentos y convierte a minúsculas para comparar respuestas |

#### Funciones de persistencia
| Función | Descripción |
|---------|-------------|
| `cargar_adivinanzas_personalizadas()` | Lee adivinanzas del usuario desde JSON |
| `guardar_adivinanzas_personalizadas(datos)` | Guarda adivinanzas en JSON |
| `cargar_config()` | Lee configuración (tiempo, intentos) |
| `guardar_config(datos)` | Guarda configuración |
| `cargar_estadisticas()` | Lee estadísticas de partidas |
| `guardar_estadisticas(datos)` | Guarda estadísticas |
| `obtener_niveles_completos()` | Combina adivinanzas base + personalizadas |

#### Clase principal: `JuegoAdivinanzas(tk.Tk)`
Aplicación principal que hereda de `tk.Tk`.

**Atributos de estado:**
- `nombre`, `nivel_actual`, `preguntas`, `indice_actual`, `puntos`
- `intentos`, `tiempo_inicio`, `timer_activo`, `resultados`
- `tiempo_por_adivinanza`, `intentos_maximos` (configurables)

**Métodos de pantalla:**
- `mostrar_pantalla_bienvenida()` - Menú principal
- `mostrar_pantalla_juego()` - Pantalla de adivinanza activa
- `mostrar_pantalla_resultados()` - Pantalla final con puntuación
- `mostrar_anadir_adivinanzas()` - Formulario para añadir adivinanzas
- `mostrar_configuracion()` - Ventana de configuración
- `mostrar_estadisticas()` - Ventana de estadísticas
- `mostrar_instrucciones()` - Ventana de instrucciones
- `mostrar_acerca_de()` - Ventana "Acerca de"

**Métodos de lógica:**
- `iniciar_juego()` - Inicia partida con parámetros seleccionados
- `verificar_respuesta()` - Comprueba la respuesta del usuario
- `siguiente_adivinanza()` - Avanza a la siguiente
- `actualizar_timer()` - Actualiza el contador (usa `after()`)
- `_mostrar_feedback()` - Muestra ventana emergente con resultado
- `volver_al_menu()` - Regresa al menú principal
- `cerrar_app()` - Cierra la aplicación

### `adivinanzas.py`

Versión simplificada para consola. Flujo lineal:
1. `mostrar_banner()` - Imprime título
2. `seleccionar_nivel()` - Pide nivel al usuario
3. `jugar()` - Bucle principal: muestra adivinanza, pide respuesta, verifica

---

## Archivos de datos

### `adivinanzas_personalizadas.json`
```json
{
  "1": [{"pregunta": "...", "respuesta": "..."}],
  "2": [],
  "3": []
}
```
- Claves: "1" (Fácil), "2" (Medio), "3" (Difícil)
- Cada valor: lista de objetos `{pregunta, respuesta}`

### `config_adivinanzas.json`
```json
{"tiempo": 60, "intentos": 3}
```
- `tiempo`: segundos por adivinanza (10-300)
- `intentos`: intentos máximos por adivinanza (1-10)

### `estadisticas_adivinanzas.json`
```json
{
  "partidas": 0,
  "mejor_puntuacion": 0,
  "total_aciertos": 0,
  "total_jugadas": 0
}
```

---

## Flujo de la aplicación

```
[Menú] → Nombre + Nivel + Opciones
    ↓
[Jugar] → Carga preguntas (base + personalizadas)
    ↓
[Pantalla juego] → Muestra adivinanza + timer + input
    ↓
[Verificar] → Compara respuesta (normalizada)
    ├─ Correcto → Feedback → Siguiente
    ├─ Incorrecto (intentos restantes) → Mensaje → Reintentar
    └─ Sin intentos → Feedback con respuesta → Siguiente
    ↓
[Última adivinanza] → [Resultados]
    ↓
[Resultados] → Guarda estadísticas → Volver al menú / Cerrar
```

---

## Funciones principales

### Comparación de respuestas
```python
normalizar("Plátano")  # → "platano"
normalizar("PLATANO")  # → "platano"
```
Usa `unicodedata.normalize("NFD")` para eliminar acentos diacríticos.

### Timer
El timer usa `after(500, ...)` en lugar de hilos para evitar problemas de concurrencia con tkinter. Se actualiza cada 500 ms.

### Feedback
Se muestra en ventana `Toplevel` independiente para garantizar visibilidad en cualquier tamaño de pantalla.

---

## Buenas prácticas aplicadas

1. **Separación de datos**: Adivinanzas base en código, personalizadas en JSON
2. **Configuración persistente**: Tiempo e intentos guardados entre sesiones
3. **Manejo de errores**: `try/except` en carga/guardado de archivos
4. **Codificación UTF-8**: Explícita en archivos JSON para español
5. **Docstrings**: En funciones y métodos principales
6. **Constantes**: Valores configurables en mayúsculas
7. **Responsabilidad única**: Cada método tiene una función clara
8. **Sin dependencias externas**: Solo biblioteca estándar de Python

---

## Trazabilidad de mejoras

Resumen de las iteraciones y peticiones que guiaron el desarrollo:

| Iteración | Petición | Mejoras realizadas |
|-----------|----------|---------------------|
| 1 | Crear interfaz gráfica interactiva y bonita | Paso de consola a GUI con tkinter; pantallas de bienvenida, juego y resultados; timer visual; tema oscuro |
| 2 | Corregir: adivinanzas no se ven, contador no funciona | Cambio a tkinter estándar (sin CustomTkinter); timer con `after()`; layout ajustado |
| 3 | Mejorar respuestas al acabar, UX general | Feedback inline variado; mensajes motivadores; barra de progreso; normalización de respuestas |
| 4 | Corregir: botón Continuar, Salir→Volver al menú, guardar nombre, mensajes al fallar | Ventana emergente para feedback; botones renombrados; nombre persistente; mensajes con intentos restantes |
| 5 | Optimizar dimensiones, autoadaptable | Ventana principal ~90% pantalla; popup ~45%; scroll en contenido; maximizado en Windows |
| 6 | Mejorar ventana emergente y visualización | Botón Continuar destacado; zona inferior blanca; colores más contrastados |
| 7 | Permitir añadir adivinanzas, mejorar menú, más valor | Formulario para añadir; modo mezcla; instrucciones; menú compacto en grid |
| 8 | Optimizar espacio del menú, más mejoras | Layout compacto sin scroll; cantidad (5/10/15/todas); Config; Estadísticas |
| 9 | Última ola + documentación | Acerca de; donaciones; DOCUMENTACION.md; README actualizado |

---

## Reflexión: IA en el desarrollo

*Si bien la IA es una herramienta muy poderosa y con un gran potencial, aún está en fase de desarrollo constante, buscando mejorar e implementar muchas funciones y cararacteristicas para hacerla más sobresaliente, aún es necesario depurar y guiar a la IA para hacer un desarrollo de calidad, enfocado en UX, buenas prácticas y demás aspectos de gran impacto en un desarrollo. Por lo que se ven las limitaciones, no es completamente independiente, y necesita de constante supervisión y guia para poder usar todo su potencial, además, usarla ayuda más en aspectos como la gestión de herramientas para desarrollar un proyecto, por lo que ayuda a obtener experiencia como lider, y como administrador de proyectos, a medida que se va superando cada problema e inconveniente sobre la marcha.*

---

## Notas finales

- El juego es completamente gratuito.
- Las rutas de archivos se resuelven con `os.path.dirname(os.path.abspath(__file__))` para funcionar desde cualquier directorio de trabajo.

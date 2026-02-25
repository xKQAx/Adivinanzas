"""
Juego de Adivinanzas - Interfaz Gráfica
Versión con tkinter estándar (sin dependencias externas).
"""

import json
import os
import random
import unicodedata
import tkinter as tk
from tkinter import ttk, messagebox
import time

ARCHIVO_ADIVINANZAS = "adivinanzas_personalizadas.json"
ARCHIVO_CONFIG = "config_adivinanzas.json"
ARCHIVO_ESTADISTICAS = "estadisticas_adivinanzas.json"


# Mensajes variados para feedback
MENSAJES_CORRECTO = [
    "¡Excelente, {nombre}! ¡Lo tienes!",
    "¡Muy bien, {nombre}! ¡Así se hace!",
    "¡Perfecto! ¡Era {respuesta}!",
    "¡Genial, {nombre}! ¡Correcto!",
    "¡Bravo! ¡Lo adivinaste!",
]
MENSAJES_CORRECTO_PRIMER_INTENTO = [
    "¡Increíble! ¡A la primera, {nombre}!",
    "¡Wow! ¡Ni un solo fallo!",
    "¡Impresionante! ¡Respuesta perfecta!",
]
MENSAJES_INCORRECTO = [
    "¡Incorrecto! Intenta de nuevo, {nombre}. Te quedan {restantes} intentos.",
    "No es esa. ¡Intenta de nuevo! Te quedan {restantes} intentos.",
    "¡Prueba otra vez! Te quedan {restantes} intentos.",
]
MENSAJES_SIN_INTENTOS = [
    "Se agotaron los intentos. La respuesta era «{respuesta}». ¡Haz clic en Continuar para seguir con las demás!",
    "La respuesta correcta era «{respuesta}». ¡Continuar para la siguiente adivinanza!",
]
MENSAJES_TIEMPO = [
    "Se acabó el tiempo. Era «{respuesta}».",
    "¡El reloj no perdona! La respuesta: «{respuesta}».",
]
MENSAJES_RESULTADO_PERFECTO = [
    "¡{nombre}, eres un genio de las adivinanzas!",
    "¡Perfecto! ¡No se te escapó ninguna!",
    "¡Increíble! ¡Puntuación impecable!",
]
MENSAJES_RESULTADO_BUENO = [
    "¡Muy buen trabajo, {nombre}! Casi perfecto.",
    "¡Bien hecho! Vas por buen camino.",
    "¡Buen resultado! Sigue así.",
]
MENSAJES_RESULTADO_REGULAR = [
    "¡Sigue practicando, {nombre}! La práctica hace al maestro.",
    "Cada intento te acerca más. ¡No te rindas!",
    "¡La próxima vez irá mejor!",
]


def normalizar(texto):
    """Normaliza texto para comparación (sin acentos, minúsculas)."""
    if not texto:
        return ""
    nfd = unicodedata.normalize("NFD", texto.lower().strip())
    return "".join(c for c in nfd if unicodedata.category(c) != "Mn")


# =========================
# CONFIGURACIÓN
# =========================

TIEMPO_POR_ADIVINANZA = 60
INTENTOS_MAXIMOS = 3

NIVELES_BASE = {
    "1": {"nombre": "FÁCIL", "color": "#22c55e", "preguntas": [
        {"pregunta": "Blanca por dentro, verde por fuera. Si quieres que te lo diga, espera.", "respuesta": "pera"},
        {"pregunta": "Oro parece, plata no es.", "respuesta": "platano"},
        {"pregunta": "Tengo agujas pero no sé coser.", "respuesta": "reloj"},
        {"pregunta": "Cuanto más le quitas, más grande se hace.", "respuesta": "agujero"},
        {"pregunta": "Tengo dientes pero no muerdo.", "respuesta": "peine"},
    ]},
    "2": {"nombre": "MEDIO", "color": "#f59e0b", "preguntas": [
        {"pregunta": "Vuelo sin alas, lloro sin ojos.", "respuesta": "nube"},
        {"pregunta": "Siempre corre pero nunca camina.", "respuesta": "rio"},
        {"pregunta": "Tiene ciudades pero no casas, ríos pero no agua.", "respuesta": "mapa"},
        {"pregunta": "Cuanto más lavas, más sucio se vuelve.", "respuesta": "agua"},
        {"pregunta": "No es cama ni es león y desaparece en cualquier rincón.", "respuesta": "camaleon"},
    ]},
    "3": {"nombre": "DIFÍCIL", "color": "#ef4444", "preguntas": [
        {"pregunta": "Si lo nombras desaparece. ¿Qué es?", "respuesta": "silencio"},
        {"pregunta": "Entre más grande soy, menos se ve.", "respuesta": "oscuridad"},
        {"pregunta": "Tiene llaves pero no abre puertas.", "respuesta": "piano"},
        {"pregunta": "No tiene boca pero siempre habla.", "respuesta": "telefono"},
        {"pregunta": "Cae pero nunca se levanta.", "respuesta": "lluvia"},
    ]}
}


def cargar_adivinanzas_personalizadas():
    """Carga adivinanzas personalizadas desde JSON."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_ADIVINANZAS)
        if os.path.exists(ruta):
            with open(ruta, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {"1": [], "2": [], "3": []}


def guardar_adivinanzas_personalizadas(datos):
    """Guarda adivinanzas personalizadas en JSON."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_ADIVINANZAS)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def cargar_config():
    """Carga configuración guardada."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_CONFIG)
        if os.path.exists(ruta):
            with open(ruta, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {"tiempo": 60, "intentos": 3}


def guardar_config(datos):
    """Guarda configuración."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_CONFIG)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f)
        return True
    except Exception:
        return False


def cargar_estadisticas():
    """Carga estadísticas de partidas."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_ESTADISTICAS)
        if os.path.exists(ruta):
            with open(ruta, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {"partidas": 0, "mejor_puntuacion": 0, "total_aciertos": 0, "total_jugadas": 0}


def guardar_estadisticas(datos):
    """Guarda estadísticas."""
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_ESTADISTICAS)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f)
        return True
    except Exception:
        return False


def obtener_niveles_completos():
    """Devuelve niveles con adivinanzas base + personalizadas."""
    personalizadas = cargar_adivinanzas_personalizadas()
    niveles = {}
    for clave, datos in NIVELES_BASE.items():
        preguntas = datos["preguntas"].copy() + personalizadas.get(clave, [])
        niveles[clave] = {**datos, "preguntas": preguntas}
    return niveles


class JuegoAdivinanzas(tk.Tk):
    """Aplicación principal del juego de adivinanzas."""

    def __init__(self):
        super().__init__()
        self.title("Juego de Adivinanzas Pro")
        self.configure(bg="#2b2b2b")

        # Usar máximo espacio vertical disponible (~90% de la pantalla, autoadaptable)
        self.update_idletasks()
        sw = max(800, self.winfo_screenwidth())
        sh = max(600, self.winfo_screenheight())
        w = int(sw * 0.9)
        h = int(sh * 0.9)
        x = (sw - w) // 2
        y = max(0, (sh - h) // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")
        self.minsize(450, 450)
        try:
            self.state("zoomed")
        except tk.TclError:
            pass

        self.configure(bg="#2b2b2b")

        # Estilo para la barra de progreso
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TProgressbar", troughcolor="#374151", background="#22c55e", thickness=12)

        # Configuración (cargada o por defecto)
        config = cargar_config()
        self.tiempo_por_adivinanza = config.get("tiempo", TIEMPO_POR_ADIVINANZA)
        self.intentos_maximos = config.get("intentos", INTENTOS_MAXIMOS)

        # Variables de estado
        self.nombre = ""
        self.nivel_actual = None
        self.preguntas = []
        self.modo_mezcla = False
        self.indice_actual = 0
        self.puntos = 0
        self.intentos = 0
        self.tiempo_inicio = 0
        self.timer_activo = False
        self.timer_after_id = None
        self.resultados = []  # [(correcto, intentos), ...]

        # Contenedor principal con scroll para ventanas pequeñas
        self.canvas = tk.Canvas(self, bg="#2b2b2b", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)

        self.contenedor = tk.Frame(self.canvas, bg="#2b2b2b", padx=40, pady=30)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.contenedor, anchor="nw")
        self.contenedor.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.bind("<Configure>", self._on_configure)

        self.mostrar_pantalla_bienvenida()

    def _on_configure(self, event=None):
        """Ajusta el ancho del contenido al canvas al redimensionar."""
        if event and event.widget == self:
            self.canvas.itemconfig(self.canvas_window, width=event.width)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def limpiar_pantalla(self):
        """Elimina todos los widgets del contenedor."""
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    def mostrar_pantalla_bienvenida(self):
        """Pantalla de bienvenida compacta - todo visible sin scroll."""
        self.limpiar_pantalla()
        self.niveles = obtener_niveles_completos()

        # Layout en grid para optimizar espacio
        main = tk.Frame(self.contenedor, bg="#2b2b2b")
        main.pack(fill="both", expand=True)

        # Fila 0: Título compacto
        tk.Label(main, text="🎮 Adivinanzas Pro", font=("Segoe UI", 22, "bold"), fg="#a78bfa", bg="#2b2b2b").grid(row=0, column=0, columnspan=3, pady=(0, 5))
        tk.Label(main, text=f"{self.tiempo_por_adivinanza} s · {self.intentos_maximos} intentos", font=("Segoe UI", 11), fg="#94a3b8", bg="#2b2b2b").grid(row=1, column=0, columnspan=3, pady=(0, 15))

        # Fila 2: Nombre
        tk.Label(main, text="Nombre:", font=("Segoe UI", 12), fg="white", bg="#2b2b2b").grid(row=2, column=0, sticky="w", padx=(0, 10), pady=5)
        self.entry_nombre = tk.Entry(main, font=("Segoe UI", 13), width=28, bg="#374151", fg="white", insertbackground="white", relief="flat")
        self.entry_nombre.grid(row=2, column=1, columnspan=2, sticky="ew", pady=5, ipady=6, ipadx=8)
        if self.nombre:
            self.entry_nombre.insert(0, self.nombre)
        self.entry_nombre.bind("<Return>", lambda e: self.iniciar_juego())

        # Fila 3: Niveles en horizontal (botones)
        tk.Label(main, text="Nivel:", font=("Segoe UI", 12), fg="white", bg="#2b2b2b").grid(row=3, column=0, sticky="w", padx=(0, 10), pady=8)
        frame_niveles = tk.Frame(main, bg="#2b2b2b")
        frame_niveles.grid(row=3, column=1, columnspan=2, sticky="w", pady=8)
        self.nivel_var = tk.StringVar(value="1")
        for clave, datos in self.niveles.items():
            count = len(datos["preguntas"])
            tk.Radiobutton(
                frame_niveles,
                text=f"{datos['nombre']} ({count})",
                variable=self.nivel_var,
                value=clave,
                font=("Segoe UI", 11),
                fg=datos["color"],
                bg="#2b2b2b",
                selectcolor="#374151",
                activebackground="#2b2b2b",
                activeforeground=datos["color"]
            ).pack(side="left", padx=(0, 15))

        # Fila 4: Modo mezcla + Cantidad
        self.modo_mezcla_var = tk.BooleanVar(value=False)
        tk.Checkbutton(main, text="Mezcla", variable=self.modo_mezcla_var, font=("Segoe UI", 11), fg="#a78bfa", bg="#2b2b2b", selectcolor="#374151", activebackground="#2b2b2b", activeforeground="#a78bfa").grid(row=4, column=0, sticky="w", pady=5)
        tk.Label(main, text="Cantidad:", font=("Segoe UI", 11), fg="#94a3b8", bg="#2b2b2b").grid(row=4, column=1, sticky="w", padx=(0, 5))
        self.cantidad_var = tk.StringVar(value="todas")
        opt_cant = tk.OptionMenu(main, self.cantidad_var, "todas", "5", "10", "15")
        opt_cant.config(font=("Segoe UI", 10), bg="#374151", fg="white", activebackground="#4b5563", activeforeground="white")
        opt_cant.grid(row=4, column=2, sticky="w", pady=5)

        # Fila 5: Botón JUGAR grande
        btn_jugar = tk.Button(
            main,
            text="  ▶  JUGAR  ",
            font=("Segoe UI", 16, "bold"),
            bg="#7c3aed",
            fg="white",
            activebackground="#6d28d9",
            activeforeground="white",
            relief="raised",
            bd=2,
            cursor="hand2",
            padx=35,
            pady=12,
            command=self.iniciar_juego
        )
        btn_jugar.grid(row=5, column=0, columnspan=3, pady=20)

        # Fila 6: Botones secundarios en una línea
        frame_sec = tk.Frame(main, bg="#2b2b2b")
        frame_sec.grid(row=6, column=0, columnspan=3, pady=10)
        tk.Button(frame_sec, text="➕ Añadir", font=("Segoe UI", 11), fg="#22c55e", bg="#374151", relief="raised", bd=1, cursor="hand2", padx=15, pady=6, command=self.mostrar_anadir_adivinanzas).pack(side="left", padx=5)
        tk.Button(frame_sec, text="ℹ Instrucciones", font=("Segoe UI", 11), fg="#60a5fa", bg="#374151", relief="raised", bd=1, cursor="hand2", padx=15, pady=6, command=self.mostrar_instrucciones).pack(side="left", padx=5)
        tk.Button(frame_sec, text="⚙ Config", font=("Segoe UI", 11), fg="#f59e0b", bg="#374151", relief="raised", bd=1, cursor="hand2", padx=15, pady=6, command=self.mostrar_configuracion).pack(side="left", padx=5)
        tk.Button(frame_sec, text="📊 Estadísticas", font=("Segoe UI", 11), fg="#a78bfa", bg="#374151", relief="raised", bd=1, cursor="hand2", padx=15, pady=6, command=self.mostrar_estadisticas).pack(side="left", padx=5)
        tk.Button(frame_sec, text="ℹ Acerca de", font=("Segoe UI", 11), fg="#94a3b8", bg="#374151", relief="raised", bd=1, cursor="hand2", padx=15, pady=6, command=self.mostrar_acerca_de).pack(side="left", padx=5)

        main.columnconfigure(1, weight=1)

    def mostrar_configuracion(self):
        """Ventana de configuración (tiempo e intentos)."""
        config = cargar_config()
        popup = tk.Toplevel(self)
        popup.title("Configuración")
        popup.configure(bg="#374151")
        popup.geometry("320x200")
        popup.transient(self)
        f = tk.Frame(popup, bg="#374151", padx=25, pady=25)
        f.pack(fill="both", expand=True)
        tk.Label(f, text="Tiempo por adivinanza (seg):", font=("Segoe UI", 12), fg="white", bg="#374151").pack(anchor="w")
        var_tiempo = tk.StringVar(value=str(config.get("tiempo", 60)))
        tk.Entry(f, textvariable=var_tiempo, font=("Segoe UI", 12), width=8).pack(anchor="w", pady=(5, 15))
        tk.Label(f, text="Intentos máximos:", font=("Segoe UI", 12), fg="white", bg="#374151").pack(anchor="w")
        var_intentos = tk.StringVar(value=str(config.get("intentos", 3)))
        tk.Entry(f, textvariable=var_intentos, font=("Segoe UI", 12), width=8).pack(anchor="w", pady=(5, 20))
        def _guardar():
            try:
                t, i = int(var_tiempo.get()), int(var_intentos.get())
                if 10 <= t <= 300 and 1 <= i <= 10:
                    guardar_config({"tiempo": t, "intentos": i})
                    self.tiempo_por_adivinanza, self.intentos_maximos = t, i
                    messagebox.showinfo("Guardado", "Configuración actualizada.")
                    popup.destroy()
                else:
                    messagebox.showwarning("Valores", "Tiempo: 10-300 s. Intentos: 1-10.")
            except ValueError:
                messagebox.showwarning("Error", "Usa números válidos.")
        tk.Button(f, text="Guardar", font=("Segoe UI", 12), bg="#22c55e", fg="white", relief="raised", bd=2, padx=20, pady=8, cursor="hand2", command=_guardar).pack(pady=5)

    def mostrar_acerca_de(self):
        """Ventana Acerca de"""
        msg = """🎮 Adivinanzas Pro
Versión 1.0

Desarrollado con Python y tkinter.

---
¿Te gustaría apoyar el desarrollo de
Adivinanzas Pro Max - Premium?

¡Se aceptan donaciones! 💜
📱 311 852 6409

"""
        messagebox.showinfo("Acerca de", msg)

    def mostrar_estadisticas(self):
        """Muestra estadísticas de partidas jugadas."""
        stats = cargar_estadisticas()
        msg = f"""📊 ESTADÍSTICAS

Partidas jugadas: {stats.get('partidas', 0)}
Mejor puntuación: {stats.get('mejor_puntuacion', 0)} adivinanzas
Total aciertos: {stats.get('total_aciertos', 0)}
Total adivinanzas jugadas: {stats.get('total_jugadas', 0)}"""
        messagebox.showinfo("Estadísticas", msg)

    def mostrar_instrucciones(self):
        """Muestra ventana con instrucciones del juego."""
        config = cargar_config()
        t, i = config.get("tiempo", 60), config.get("intentos", 3)
        msg = f"""🎮 CÓMO JUGAR

1. Escribe tu nombre y selecciona un nivel.

2. Tienes {t} segundos por cada adivinanza.

3. Tienes {i} intentos para acertar cada una.

4. Escribe tu respuesta y pulsa Verificar o Enter.

5. Las respuestas aceptan mayúsculas/minúsculas y con o sin acentos.

6. Modo mezcla: adivinanzas de todos los niveles.

7. Cantidad: elige cuántas adivinanzas jugar (5, 10, 15 o todas).

8. Config: ajusta tiempo e intentos. Estadísticas: ve tu progreso.

¡Buena suerte! 🍀"""
        messagebox.showinfo("Instrucciones", msg)

    def mostrar_anadir_adivinanzas(self):
        """Muestra formulario para añadir adivinanzas."""
        self.limpiar_pantalla()

        tk.Label(
            self.contenedor,
            text="➕ Añadir adivinanza",
            font=("Segoe UI", 24, "bold"),
            fg="#22c55e",
            bg="#2b2b2b"
        ).pack(pady=(0, 25))

        frame_form = tk.Frame(self.contenedor, bg="#374151", padx=40, pady=30)
        frame_form.pack(fill="x", pady=15)

        tk.Label(frame_form, text="Pregunta / Adivinanza:", font=("Segoe UI", 13), fg="white", bg="#374151").pack(anchor="w")
        entry_pregunta = tk.Text(frame_form, height=3, font=("Segoe UI", 13), bg="#1f2937", fg="white", insertbackground="white", wrap="word", relief="flat", padx=10, pady=10)
        entry_pregunta.pack(pady=(8, 15), fill="x")

        tk.Label(frame_form, text="Respuesta correcta:", font=("Segoe UI", 13), fg="white", bg="#374151").pack(anchor="w")
        entry_respuesta = tk.Entry(frame_form, font=("Segoe UI", 14), width=35, bg="#1f2937", fg="white", insertbackground="white", relief="flat")
        entry_respuesta.pack(pady=(8, 15), fill="x", ipady=8, ipadx=10)

        tk.Label(frame_form, text="Nivel:", font=("Segoe UI", 13), fg="white", bg="#374151").pack(anchor="w")
        nivel_add_var = tk.StringVar(value="1")
        for clave, datos in obtener_niveles_completos().items():
            tk.Radiobutton(frame_form, text=datos["nombre"], variable=nivel_add_var, value=clave, font=("Segoe UI", 12), fg="white", bg="#374151", selectcolor="#1f2937", activebackground="#374151", activeforeground="white").pack(anchor="w", pady=3)

        def _guardar():
            pregunta = entry_pregunta.get("1.0", tk.END).strip()
            respuesta = entry_respuesta.get().strip()
            if not pregunta or not respuesta:
                messagebox.showwarning("Campos vacíos", "Escribe la pregunta y la respuesta.")
                return
            personalizadas = cargar_adivinanzas_personalizadas()
            nivel = nivel_add_var.get()
            personalizadas[nivel].append({"pregunta": pregunta, "respuesta": respuesta})
            if guardar_adivinanzas_personalizadas(personalizadas):
                messagebox.showinfo("Guardado", "¡Adivinanza añadida correctamente!")
                entry_pregunta.delete("1.0", tk.END)
                entry_respuesta.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "No se pudo guardar.")

        frame_btns = tk.Frame(self.contenedor, bg="#2b2b2b")
        frame_btns.pack(pady=25)

        tk.Button(
            frame_btns,
            text="  💾 Guardar adivinanza  ",
            font=("Segoe UI", 13, "bold"),
            bg="#22c55e",
            fg="white",
            activebackground="#16a34a",
            activeforeground="white",
            relief="raised",
            bd=2,
            cursor="hand2",
            padx=25,
            pady=10,
            command=_guardar
        ).pack(side="left", padx=8)

        tk.Button(
            frame_btns,
            text="  ← Volver al menú  ",
            font=("Segoe UI", 13),
            fg="#a78bfa",
            bg="#374151",
            activebackground="#4b5563",
            activeforeground="#a78bfa",
            relief="raised",
            bd=1,
            cursor="hand2",
            padx=25,
            pady=10,
            command=self.mostrar_pantalla_bienvenida
        ).pack(side="left", padx=8)

        tk.Label(self.contenedor, text="Las adivinanzas se guardan en adivinanzas_personalizadas.json", font=("Segoe UI", 10), fg="#6b7280", bg="#2b2b2b").pack(pady=15)

    def iniciar_juego(self):
        """Inicia el juego con los datos del usuario."""
        self.nombre = self.entry_nombre.get().strip()
        if not self.nombre:
            messagebox.showwarning("Nombre requerido", "Por favor, escribe tu nombre.")
            return

        self.modo_mezcla = self.modo_mezcla_var.get()
        self.nivel_actual = self.nivel_var.get()

        if self.modo_mezcla:
            self.preguntas = []
            for datos in self.niveles.values():
                self.preguntas.extend([p.copy() for p in datos["preguntas"]])
            self.nivel_actual = "mezcla"
        else:
            self.preguntas = [p.copy() for p in self.niveles[self.nivel_actual]["preguntas"]]

        if not self.preguntas:
            messagebox.showwarning("Sin adivinanzas", "No hay adivinanzas en este nivel. ¡Añade algunas primero!")
            return

        # Limitar cantidad si se eligió
        cantidad = self.cantidad_var.get()
        if cantidad != "todas":
            try:
                n = int(cantidad)
                self.preguntas = random.sample(self.preguntas, min(n, len(self.preguntas)))
            except ValueError:
                pass

        random.shuffle(self.preguntas)
        self.indice_actual = 0
        self.puntos = 0
        self.resultados = []

        self.mostrar_pantalla_juego()

    def mostrar_pantalla_juego(self):
        """Muestra la pantalla de una adivinanza."""
        self.limpiar_pantalla()

        if self.indice_actual >= len(self.preguntas):
            self.mostrar_pantalla_resultados()
            return

        item = self.preguntas[self.indice_actual]
        self.intentos = 0
        self.tiempo_inicio = time.time()
        self.timer_activo = True

        # Barra de progreso visual (puntos por adivinanza)
        self.frame_progreso = tk.Frame(self.contenedor, bg="#2b2b2b")
        self.frame_progreso.pack(fill="x", pady=(0, 10))
        for i in range(len(self.preguntas)):
            if i < self.indice_actual:
                txt, color = ("✓", "#22c55e") if self.resultados[i][0] else ("✗", "#ef4444")
            elif i == self.indice_actual:
                txt, color = "●", "#a78bfa"
            else:
                txt, color = "○", "#4b5563"
            tk.Label(self.frame_progreso, text=txt, font=("Segoe UI", 14), fg=color, bg="#2b2b2b").pack(side="left", padx=2)

        # Barra superior
        frame_superior = tk.Frame(self.contenedor, bg="#2b2b2b")
        frame_superior.pack(fill="x", pady=(0, 10))

        nombre_nivel = "MEZCLA" if self.nivel_actual == "mezcla" else self.niveles[self.nivel_actual]["nombre"]
        color_nivel = "#a78bfa" if self.nivel_actual == "mezcla" else self.niveles[self.nivel_actual].get("color", "#22c55e")
        tk.Label(
            frame_superior,
            text=f"Nivel {nombre_nivel}",
            font=("Segoe UI", 12, "bold"),
            fg=color_nivel,
            bg="#2b2b2b"
        ).pack(side="left")

        tk.Label(
            frame_superior,
            text=f"Adivinanza {self.indice_actual + 1}/{len(self.preguntas)}  |  Puntos: {self.puntos}",
            font=("Segoe UI", 12),
            fg="#9ca3af",
            bg="#2b2b2b"
        ).pack(side="right")

        # Timer
        frame_timer = tk.Frame(self.contenedor, bg="#2b2b2b")
        frame_timer.pack(fill="x", pady=(0, 5))

        self.label_tiempo = tk.Label(
            frame_timer,
            text=f"{self.tiempo_por_adivinanza} segundos",
            font=("Segoe UI", 14, "bold"),
            fg="#22c55e",
            bg="#2b2b2b"
        )
        self.label_tiempo.pack(anchor="e")

        self.progress_timer = ttk.Progressbar(
            self.contenedor,
            mode="determinate",
            maximum=self.tiempo_por_adivinanza,
            value=self.tiempo_por_adivinanza
        )
        self.progress_timer.pack(fill="x", pady=(0, 20))

        # ADIVINANZA - Recuadro destacado
        frame_pregunta = tk.Frame(self.contenedor, bg="#374151", padx=35, pady=30)
        frame_pregunta.pack(fill="both", expand=True, pady=15)

        self.label_pregunta = tk.Label(
            frame_pregunta,
            text=item["pregunta"],
            font=("Segoe UI", 19, "bold"),
            fg="#f8fafc",
            bg="#374151",
            wraplength=650,
            justify="center"
        )
        self.label_pregunta.pack(expand=True, pady=25)

        # Intentos
        self.label_intentos = tk.Label(
            self.contenedor,
            text=f"Intentos: {self.intentos}/{self.intentos_maximos}",
            font=("Segoe UI", 12),
            fg="#9ca3af",
            bg="#2b2b2b"
        )
        self.label_intentos.pack(pady=10)

        # Input respuesta (guardamos referencia para ocultar al mostrar feedback)
        self.frame_respuesta = tk.Frame(self.contenedor, bg="#2b2b2b")
        self.frame_respuesta.pack(fill="x", pady=15)

        tk.Label(self.frame_respuesta, text="¿Cuál es la respuesta?", font=("Segoe UI", 12), fg="#9ca3af", bg="#2b2b2b").pack(anchor="w", pady=(0, 8))
        self.entry_respuesta = tk.Entry(
            self.frame_respuesta,
            font=("Segoe UI", 16),
            width=35,
            bg="#374151",
            fg="white",
            insertbackground="white",
            relief="flat",
            highlightthickness=2,
            highlightbackground="#4b5563",
            highlightcolor="#7c3aed"
        )
        self.entry_respuesta.pack(side="left", padx=(0, 10), ipady=10, ipadx=15)
        self.entry_respuesta.bind("<Return>", lambda e: self.verificar_respuesta())
        self.entry_respuesta.focus_set()

        btn_verificar = tk.Button(
            self.frame_respuesta,
            text="  ✓ Verificar  ",
            font=("Segoe UI", 14, "bold"),
            bg="#22c55e",
            fg="white",
            activebackground="#16a34a",
            activeforeground="white",
            relief="raised",
            bd=2,
            cursor="hand2",
            padx=22,
            pady=10,
            command=self.verificar_respuesta
        )
        btn_verificar.pack(side="left")

        frame_botones_juego = tk.Frame(self.contenedor, bg="#2b2b2b")
        frame_botones_juego.pack(pady=15)

        tk.Button(
            frame_botones_juego,
            text="  Volver al menú  ",
            font=("Segoe UI", 12, "bold"),
            fg="#a78bfa",
            bg="#374151",
            activebackground="#4b5563",
            activeforeground="#a78bfa",
            relief="raised",
            bd=1,
            cursor="hand2",
            padx=18,
            pady=8,
            command=self.volver_al_menu
        ).pack(side="left", padx=8)

        tk.Button(
            frame_botones_juego,
            text="  Cerrar aplicación  ",
            font=("Segoe UI", 12),
            fg="#94a3b8",
            bg="#374151",
            activebackground="#4b5563",
            activeforeground="#94a3b8",
            relief="raised",
            bd=1,
            cursor="hand2",
            padx=18,
            pady=8,
            command=self.cerrar_app
        ).pack(side="left", padx=8)

        self.actualizar_timer()

    def actualizar_timer(self):
        """Actualiza el timer cada 500ms."""
        if not self.timer_activo:
            return

        tiempo_transcurrido = time.time() - self.tiempo_inicio
        tiempo_restante = max(0, self.tiempo_por_adivinanza - tiempo_transcurrido)

        self.progress_timer["value"] = tiempo_restante
        self.label_tiempo["text"] = f"{int(tiempo_restante)} segundos"
        if tiempo_restante <= 10:
            self.label_tiempo["fg"] = "#ef4444"
        else:
            self.label_tiempo["fg"] = "#22c55e"

        if tiempo_restante <= 0:
            self.tiempo_agotado()
        else:
            self.timer_after_id = self.after(500, self.actualizar_timer)

    def tiempo_agotado(self):
        """Se ejecuta cuando se acaba el tiempo."""
        self.timer_activo = False
        if self.timer_after_id:
            self.after_cancel(self.timer_after_id)
            self.timer_after_id = None
        item = self.preguntas[self.indice_actual]
        self.resultados.append((False, 0))  # Fallo por tiempo
        self._mostrar_feedback("tiempo", random.choice(MENSAJES_TIEMPO).format(respuesta=item["respuesta"]), item["respuesta"])

    def _mostrar_feedback(self, tipo, mensaje, respuesta_correcta=None):
        """Muestra feedback en ventana emergente (siempre visible, cualquier tamaño de pantalla)."""
        self.frame_respuesta.pack_forget()
        self.frame_progreso.pack_forget()

        bg_color = "#16a34a" if tipo == "correcto" else "#d97706" if tipo == "tiempo" else "#b91c1c"
        icono = "✓" if tipo == "correcto" else "⏱" if tipo == "tiempo" else "✗"

        # Ventana emergente: usa ~45% de pantalla (autoadaptable)
        popup = tk.Toplevel(self)
        popup.title("Resultado")
        popup.configure(bg=bg_color)
        popup.resizable(True, True)
        popup.transient(self)
        popup.grab_set()

        popup.update_idletasks()
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        w = max(420, int(sw * 0.45))
        h = max(380, int(sh * 0.45))
        x = (sw - w) // 2
        y = (sh - h) // 2
        popup.geometry(f"{w}x{h}+{x}+{y}")
        popup.minsize(380, 350)

        # Contenido superior
        frame_contenido = tk.Frame(popup, bg=bg_color, padx=35, pady=25)
        frame_contenido.pack(fill="both", expand=True)

        tk.Label(frame_contenido, text=icono, font=("Segoe UI", 42, "bold"), fg="white", bg=bg_color).pack(pady=(0, 12))
        wraplen = max(300, w - 80)
        tk.Label(frame_contenido, text=mensaje, font=("Segoe UI", 15), fg="white", bg=bg_color, wraplength=wraplen, justify="center").pack(pady=8)
        if respuesta_correcta and tipo != "correcto":
            tk.Label(frame_contenido, text=f'Respuesta: «{respuesta_correcta}»', font=("Segoe UI", 16, "bold"), fg="white", bg=bg_color).pack(pady=10)

        # Zona del botón fija abajo (siempre visible, fondo blanco para contraste)
        frame_boton = tk.Frame(popup, bg="#ffffff", padx=30, pady=25)
        frame_boton.pack(side="bottom", fill="x")

        def _continuar():
            popup.grab_release()
            popup.destroy()
            self.siguiente_adivinanza()

        btn_cont = tk.Button(
            frame_boton,
            text="  Continuar con la siguiente  →  ",
            font=("Segoe UI", 14, "bold"),
            bg=bg_color,
            fg="white",
            activebackground=bg_color,
            activeforeground="white",
            relief="raised",
            bd=3,
            highlightthickness=0,
            cursor="hand2",
            padx=40,
            pady=16,
            command=_continuar
        )
        btn_cont.pack(fill="x")
        btn_cont.focus_set()
        popup.bind("<Return>", lambda e: _continuar())

    def verificar_respuesta(self):
        """Verifica la respuesta del usuario."""
        if not self.timer_activo:
            return

        respuesta = self.entry_respuesta.get()
        if not respuesta:
            return

        item = self.preguntas[self.indice_actual]
        self.intentos += 1
        self.label_intentos["text"] = f"Intentos: {self.intentos}/{self.intentos_maximos}"

        if normalizar(respuesta) == normalizar(item["respuesta"]):
            self.timer_activo = False
            if self.timer_after_id:
                self.after_cancel(self.timer_after_id)
                self.timer_after_id = None
            self.puntos += 1
            self.resultados.append((True, self.intentos))
            if self.intentos == 1:
                msg = random.choice(MENSAJES_CORRECTO_PRIMER_INTENTO).format(nombre=self.nombre)
            else:
                msg = random.choice(MENSAJES_CORRECTO).format(nombre=self.nombre, respuesta=item["respuesta"])
            self._mostrar_feedback("correcto", msg)
        else:
            if self.intentos >= self.intentos_maximos:
                self.timer_activo = False
                if self.timer_after_id:
                    self.after_cancel(self.timer_after_id)
                    self.timer_after_id = None
                self.resultados.append((False, self.intentos))
                msg = random.choice(MENSAJES_SIN_INTENTOS).format(respuesta=item["respuesta"])
                self._mostrar_feedback("incorrecto", msg, item["respuesta"])
            else:
                self.entry_respuesta.delete(0, tk.END)
                self.label_intentos["fg"] = "#f59e0b"
                restantes = self.intentos_maximos - self.intentos
                self.label_feedback_intento = tk.Label(
                    self.contenedor,
                    text=random.choice(MENSAJES_INCORRECTO).format(nombre=self.nombre, restantes=restantes),
                    font=("Segoe UI", 13),
                    fg="#f59e0b",
                    bg="#2b2b2b",
                    wraplength=450
                )
                self.label_feedback_intento.pack(pady=5)
                self.after(2000, self._quitar_feedback_intento)
                self.entry_respuesta.focus_set()

    def _quitar_feedback_intento(self):
        """Quita el mensaje de intento fallido tras 2 segundos."""
        if hasattr(self, "label_feedback_intento") and self.label_feedback_intento.winfo_exists():
            self.label_feedback_intento.destroy()
        if hasattr(self, "label_intentos") and self.label_intentos.winfo_exists():
            self.label_intentos["fg"] = "#9ca3af"

    def siguiente_adivinanza(self):
        """Avanza a la siguiente adivinanza."""
        self.indice_actual += 1
        self.mostrar_pantalla_juego()

    def volver_al_menu(self):
        """Vuelve al menú principal (conserva el nombre)."""
        if not messagebox.askyesno("Volver al menú", "¿Seguro que quieres volver al menú? Se perderá el progreso actual."):
            return
        self.timer_activo = False
        if self.timer_after_id:
            self.after_cancel(self.timer_after_id)
            self.timer_after_id = None
        self.mostrar_pantalla_bienvenida()

    def cerrar_app(self):
        """Cierra la aplicación."""
        if messagebox.askyesno("Cerrar", "¿Seguro que quieres cerrar la aplicación?"):
            self.quit()

    def mostrar_pantalla_resultados(self):
        """Muestra la pantalla final con la puntuación."""
        self.limpiar_pantalla()

        total = len(self.preguntas)
        porcentaje = (self.puntos / total * 100) if total > 0 else 0

        # Actualizar estadísticas
        stats = cargar_estadisticas()
        stats["partidas"] = stats.get("partidas", 0) + 1
        stats["mejor_puntuacion"] = max(stats.get("mejor_puntuacion", 0), self.puntos)
        stats["total_aciertos"] = stats.get("total_aciertos", 0) + self.puntos
        stats["total_jugadas"] = stats.get("total_jugadas", 0) + total
        guardar_estadisticas(stats)

        # Icono según resultado
        if self.puntos == total:
            icono, icono_color = "🏆", "#fbbf24"
        elif self.puntos >= total // 2:
            icono, icono_color = "👏", "#f59e0b"
        else:
            icono, icono_color = "💪", "#ef4444"

        tk.Label(self.contenedor, text=icono, font=("Segoe UI", 48), fg=icono_color, bg="#2b2b2b").pack(pady=(20, 5))
        tk.Label(
            self.contenedor,
            text="¡Fin del juego!",
            font=("Segoe UI", 26, "bold"),
            fg="#a78bfa",
            bg="#2b2b2b"
        ).pack(pady=(0, 20))

        # Tarjeta de puntuación
        frame_puntos = tk.Frame(self.contenedor, bg="#374151", padx=50, pady=25)
        frame_puntos.pack(pady=(0, 15))

        tk.Label(
            frame_puntos,
            text=f"{self.puntos} / {total}",
            font=("Segoe UI", 40, "bold"),
            fg="#22c55e",
            bg="#374151"
        ).pack()

        tk.Label(
            frame_puntos,
            text=f"{porcentaje:.0f}% de aciertos",
            font=("Segoe UI", 14),
            fg="#9ca3af",
            bg="#374151"
        ).pack(pady=5)

        # Desglose: cuántas a la primera, etc.
        a_primera = sum(1 for c, i in self.resultados if c and i == 1)
        if a_primera > 0:
            tk.Label(
                frame_puntos,
                text=f"({a_primera} a la primera)",
                font=("Segoe UI", 12),
                fg="#6ee7b7",
                bg="#374151"
            ).pack(pady=3)

        # Mensaje motivacional variado
        if self.puntos == total:
            mensaje = random.choice(MENSAJES_RESULTADO_PERFECTO).format(nombre=self.nombre)
            color = "#22c55e"
        elif self.puntos >= total // 2:
            mensaje = random.choice(MENSAJES_RESULTADO_BUENO).format(nombre=self.nombre)
            color = "#f59e0b"
        else:
            mensaje = random.choice(MENSAJES_RESULTADO_REGULAR).format(nombre=self.nombre)
            color = "#f87171"

        tk.Label(
            self.contenedor,
            text=mensaje,
            font=("Segoe UI", 16),
            fg=color,
            bg="#2b2b2b",
            wraplength=450,
            justify="center"
        ).pack(pady=20)

        frame_botones = tk.Frame(self.contenedor, bg="#2b2b2b")
        frame_botones.pack(pady=25)

        tk.Button(
            frame_botones,
            text="  Volver al menú  ",
            font=("Segoe UI", 14, "bold"),
            bg="#7c3aed",
            fg="white",
            activebackground="#6d28d9",
            activeforeground="white",
            relief="raised",
            bd=2,
            cursor="hand2",
            padx=28,
            pady=12,
            command=self.mostrar_pantalla_bienvenida
        ).pack(side="left", padx=12)

        tk.Button(
            frame_botones,
            text="  Cerrar aplicación  ",
            font=("Segoe UI", 14),
            fg="#94a3b8",
            bg="#374151",
            activebackground="#4b5563",
            activeforeground="#94a3b8",
            relief="raised",
            bd=2,
            cursor="hand2",
            padx=25,
            pady=12,
            command=self.cerrar_app
        ).pack(side="left", padx=12)

        # Donaciones
        tk.Label(
            self.contenedor,
            text="¿Adivinanzas Pro Max - Premium? Se aceptan donaciones 📱 311 852 6409",
            font=("Segoe UI", 9),
            fg="#6b7280",
            bg="#2b2b2b"
        ).pack(pady=(20, 10))


def main():
    app = JuegoAdivinanzas()
    app.mainloop()


if __name__ == "__main__":
    main()

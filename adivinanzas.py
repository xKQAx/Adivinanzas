"""
Juego de Adivinanzas - Versión Consola
Para la versión con interfaz gráfica, ejecuta: python adivinanzas_gui.py
"""
import random
import time

# =========================
# CONFIGURACIÓN DEL JUEGO
# =========================

TIEMPO_POR_ADIVINANZA = 60  # 1 minuto por cada adivinanza
INTENTOS_MAXIMOS = 3

niveles = {
    "1": {
        "nombre": "FÁCIL",
        "preguntas": [
            {"pregunta": "Blanca por dentro, verde por fuera. Si quieres que te lo diga, espera.", "respuesta": "pera"},
            {"pregunta": "Oro parece, plata no es.", "respuesta": "platano"},
            {"pregunta": "Tengo agujas pero no sé coser.", "respuesta": "reloj"},
            {"pregunta": "Cuanto más le quitas, más grande se hace.", "respuesta": "agujero"},
            {"pregunta": "Tengo dientes pero no muerdo.", "respuesta": "peine"},
        ]
    },
    "2": {
        "nombre": "MEDIO",
        "preguntas": [
            {"pregunta": "Vuelo sin alas, lloro sin ojos.", "respuesta": "nube"},
            {"pregunta": "Siempre corre pero nunca camina.", "respuesta": "rio"},
            {"pregunta": "Tiene ciudades pero no casas, ríos pero no agua.", "respuesta": "mapa"},
            {"pregunta": "Cuanto más lavas, más sucio se vuelve.", "respuesta": "agua"},
            {"pregunta": "No es cama ni es león y desaparece en cualquier rincón.", "respuesta": "camaleon"},
        ]
    },
    "3": {
        "nombre": "DIFÍCIL",
        "preguntas": [
            {"pregunta": "Si lo nombras desaparece. ¿Qué es?", "respuesta": "silencio"},
            {"pregunta": "Entre más grande soy, menos se ve.", "respuesta": "oscuridad"},
            {"pregunta": "Tiene llaves pero no abre puertas.", "respuesta": "piano"},
            {"pregunta": "No tiene boca pero siempre habla.", "respuesta": "telefono"},
            {"pregunta": "Cae pero nunca se levanta.", "respuesta": "lluvia"},
        ]
    }
}

# =========================
# FUNCIONES
# =========================

def mostrar_banner():
    print("=" * 60)
    print("🎮✨  JUEGO DE ADIVINANZAS PRO - 1 MINUTO POR ADIVINANZA ✨🎮")
    print("=" * 60)
    print("Escribe 'salir' en cualquier momento para terminar.\n")

def seleccionar_nivel():
    print("Selecciona un nivel:")
    for clave, valor in niveles.items():
        print(f"{clave}. {valor['nombre']}")
    return input("Elige 1, 2 o 3: ").strip()

def jugar():
    mostrar_banner()
    
    nombre = input("¿Cómo te llamas? ").strip()
    print(f"\n¡Bienvenido/a {nombre}! Tienes {TIEMPO_POR_ADIVINANZA} segundos para cada adivinanza.\n")
    
    nivel = seleccionar_nivel()
    
    if nivel not in niveles:
        print("Nivel inválido. Reinicia el juego.")
        return
    
    preguntas = niveles[nivel]["preguntas"]
    random.shuffle(preguntas)
    
    puntos = 0
    
    for i, item in enumerate(preguntas):
        print("\n" + "-" * 50)
        print(f"Nivel: {niveles[nivel]['nombre']}")
        print(f"Adivinanza {i+1}:")
        print(item["pregunta"])
        
        intentos = 0
        inicio = time.time()
        
        while intentos < INTENTOS_MAXIMOS:
            tiempo_transcurrido = time.time() - inicio
            tiempo_restante = TIEMPO_POR_ADIVINANZA - tiempo_transcurrido
            
            if tiempo_restante <= 0:
                print("\n⏰ ¡Se acabó el tiempo para esta adivinanza!")
                break
            
            print(f"Tiempo restante: {int(tiempo_restante)} segundos")
            respuesta = input(f"Intento {intentos+1}/{INTENTOS_MAXIMOS}: ").lower().strip()
            
            if respuesta == "salir":
                print("\n👋 ¡Gracias por jugar!")
                return
            
            if respuesta == item["respuesta"]:
                print("✅ ¡Correcto!")
                puntos += 1
                break
            else:
                print("❌ Incorrecto.")
                intentos += 1
        
        if intentos == INTENTOS_MAXIMOS or tiempo_restante <= 0:
            print(f"La respuesta correcta era: {item['respuesta']}")
    
    print("\n" + "=" * 50)
    print("🏁 FIN DEL JUEGO")
    print("=" * 50)
    print(f"Puntuación final: {puntos} de {len(preguntas)}")
    
    if puntos == len(preguntas):
        print("🏆 ¡Increíble! ¡Nivel superado perfectamente!")
    elif puntos >= len(preguntas) // 2:
        print("👏 ¡Muy buen trabajo!")
    else:
        print("😅 ¡Sigue practicando!")

# =========================
# EJECUTAR
# =========================

jugar()
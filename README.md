# 🐢 Crossy Turtle (Turtle Crossing Game)

Un juego arcade clásico estilo *Crossy Road* / *Frogger* desarrollado en Python utilizando el módulo `turtle` y los principios de la **Programación Orientada a Objetos (POO)**. 

Este proyecto corresponde al **Día 23** del bootcamp *100 Days of Code: The Complete Python Pro Bootcamp* impartido por la Dra. Angela Yu en Udemy.

---

## 🎮 Descripción del Juego

El objetivo es ayudar a la tortuga a cruzar una autopista transitada por autos que se mueven a diferentes velocidades y colores.

* Cada vez que la tortuga llega con éxito al borde superior de la pantalla, **subes de nivel** y la velocidad de los autos aumenta.
* Si la tortuga colisiona con algún vehículo, aparece el mensaje de **GAME OVER** y la partida termina.

---

## 🧠 Conceptos Aplicados

* **Programación Orientada a Objetos (POO):** Creación y gestión de clases, objetos, atributos y métodos.
* **Herencia:** Las clases `Player` y `Scoreboard` heredan directamente de `turtle.Turtle`.
* **Modularización:** Separación limpia de responsabilidades en distintos archivos `.py`.
* **Detección de colisiones:** Cálculo de distancias entre el jugador y los objetos en movimiento.
* **Control de eventos:** Manejo de entradas de teclado (`onkey`, `listen`) y actualización controlada de fotogramas (`tracer`, `update`).

---

## 📂 Estructura del Proyecto

```text
crossy-turtle/
├── main.py            # Bucle principal del juego, configuración de pantalla y colisiones
├── player.py          # Clase Player: movimiento de la tortuga y reinicio de posición
├── car_manager.py     # Clase CarManager: generación aleatoria, movimiento y velocidad de autos
└── scoreboard.py      # Clase Scoreboard: seguimiento del nivel actual y pantalla de Game Over
```

---

## 🛠️ Requisitos e Instalación

1. Asegúrate de tener **Python 3** instalado (el módulo `turtle` viene incluido en la biblioteca estándar de Python, por lo que no requiere dependencias externas).
2. Clona este repositorio:
   ```bash
   git clone [https://github.com/juanchairez/crossy-turtle.git](https://github.com/juanchairez/crossy-turtle.git)
   ```
3. Entra al directorio del proyecto y ejecuta el archivo principal:
   ```bash
   cd crossy-turtle
   python main.py
   ```

---

## 🕹️ Controles

| Tecla | Acción |
| :--- | :--- |
| `Flecha Arriba (↑)` | Mover la tortuga hacia adelante |

---

## 📅 Créditos y Contexto

* **Curso:** *100 Days of Code: The Complete Python Pro Bootcamp* — Dra. Angela Yu (Udemy)
* **Módulo:** Día 23 — Proyecto Capstone de POO (Clases y Objetos)
* **Desarrollado:** Febrero 2025

gracias Dra Angela Yu, me enseño mejor de lo q cualquier IA me puede enseñar la quiero mucho

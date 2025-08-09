#importamos las librerias necesarias
import pygame
import random

#crear la pantalla
ALTO = 600
ANCHO = 400
pantalla = pygame.display.set_mode((ALTO, ANCHO))
pygame.display.set_caption("juego de George")


#funciones para determinar el ganador
opciones = ["piedra", "papel", "tijera"]
print("bienvenido al juego")

while True:
    jugador = input("elige: piedra, papel o tijera: ")
    if jugador not in opciones:
        print("opciones no valida. intente de nuevo")
        continue

    computadora = random.choice(opciones)
    print(f"la computadora eligio {computadora}")

    if jugador == computadora:
        print("!EMPATE¡")
    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):
        print("GANASTE")
    else:
        print("perdiste")

    
import pygame
import sys

pygame.init()
pantalla = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Mover el círculo con flechas")

ROJO = (255, 0, 0)
NEGRO = (0, 0, 0)

# Posición inicial del círculo
x = 200
y = 150
radio = 30
velocidad = 5

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Teclas presionadas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= velocidad
    if teclas[pygame.K_RIGHT]:
        x += velocidad
    if teclas[pygame.K_UP]:
        y -= velocidad
    if teclas[pygame.K_DOWN]:
        y += velocidad

    pantalla.fill(NEGRO)
    pygame.draw.circle(pantalla, ROJO, (x, y), radio)
    pygame.display.flip()
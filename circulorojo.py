import pygame
import sys

# Inicializa pygame
pygame.init()

# Crea una ventana de 400x300 píxeles
ventana = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Probando pygame en Pydroid")

# Colores
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Rellenar pantalla de negro
    ventana.fill(NEGRO)

    # Dibujar un círculo rojo en el centro
    pygame.draw.circle(ventana, ROJO, (200, 150), 40)

    # Actualizar pantalla
    pygame.display.flip()
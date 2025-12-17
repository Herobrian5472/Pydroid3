import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# CIRCULO
COLOR_BLANCO = (255, 255, 255)
pygame.draw.circle(PANTALLA, COLOR_BLANCO, (200, 200), 100, 3)

# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# RECTANGULO
COLOR_ROSA = pygame.Color(255, 192, 203)
pygame.draw.rect(PANTALLA, COLOR_ROSA, ((50, 75), (150, 200)), 1) # el 1 al final es el grosor del contorno del rectangulo (1 pixel)

# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
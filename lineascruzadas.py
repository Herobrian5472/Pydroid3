import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# DIAGONALES EN ROJO
COLOR_ROJO = pygame.Color(255, 0, 0)
pygame.draw.line(PANTALLA, COLOR_ROJO, (0, 0), (400, 400))
pygame.draw.line(PANTALLA, COLOR_ROJO, (0, 400) , (400, 0))

# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
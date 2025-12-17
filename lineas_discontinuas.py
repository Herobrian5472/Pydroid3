import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# LINEAS DISCONTINUAS
COLOR_AZUL = pygame.Color(0, 0, 255)
COLOR_VERDE = pygame.Color(0, 255, 0)

puntos = [(0, 0), (50, 100), (100, 150), (250, 200), (400, 400)]
pygame.draw.lines(PANTALLA, COLOR_AZUL, False, puntos)
puntos2 = [(0, 0), (100, 50), (150,100), (200, 250), (400, 400)]
pygame.draw.lines(PANTALLA, COLOR_VERDE, False, puntos2) # este false era antes un true, pero creaba una linea en medio que no me gustaba, por eso lo dejé en false


# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
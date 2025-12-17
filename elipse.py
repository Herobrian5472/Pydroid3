import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# ELIPSE
COLOR_NARANJA = (255, 165, 0)
xx_izquierda = 100
yy_altura = 150
menor_eje = 100
mayor_eje = 200
pygame.draw.ellipse(PANTALLA, COLOR_NARANJA, (xx_izquierda, yy_altura, mayor_eje, menor_eje), 3)

# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Capitulo 5")
COLOR_NEGRO = pygame.Color(0, 0, 0)
PANTALLA.fill(COLOR_NEGRO)

# POLIGONO
puntos3 = [(200, 200), (250, 300), (300, 325), (400, 350)] # desde ese punto final crea una linea hasta el primer punto para cerrar el poligono, si quisiera hacer su otra mitad, uso las mismas coordenadas pero a la inversa
COLOR_AMARILLO = pygame.Color(255, 255, 0)
pygame.draw.polygon(PANTALLA, COLOR_AMARILLO, puntos3, 3)

# BUCLE DEL JUEGO
while 1:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			
	pygame.display.flip()
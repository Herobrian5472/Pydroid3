import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Cuadrado que rebota")


ROJO = (255, 0, 0)
AZUL = (0, 0, 255)
NEGRO = (0, 0, 0)
	
clock = pygame.time.Clock()

XX = 300
YY = 300
MOVIMIENTO = 3


# BUCLE DEL JUEGO
while 1:
	clock.tick(50)
	
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
	
	# fondo		
	PANTALLA.fill(NEGRO)
	
	# marco para distinguir bordes
	pygame.draw.rect(PANTALLA, (255, 255, 255), (0, 0, 400, 400), 3)
	
	XX += MOVIMIENTO
	YY += MOVIMIENTO
	
	if XX >= 320 and YY >= 320:
		XX = 320 # se usa 320 porque el cuadrado mide 80
		YY = 320
		MOVIMIENTO = -3
	elif XX <= 0 and YY <= 0:
		XX = 0
		YY = 0
		MOVIMIENTO = 3
		
	pygame.draw.rect(PANTALLA, ROJO, (XX, YY, 80, 80))
	pygame.display.flip()
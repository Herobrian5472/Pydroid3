import pygame, sys
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Cuadrado que rebota")


ROJO = (255, 0, 0)
AZUL = (0, 0, 255)
NEGRO = (0, 0, 0)
	
clock = pygame.time.Clock()

XX = 300
YY = 300

MOV_X = 3
MOV_Y = 3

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
	pygame.draw.rect(PANTALLA, (255, 255, 255), (0, 0, 400, 600), 3)
	
	XX += MOV_X
	YY += MOV_Y
	
	if XX <= 0 or XX + 80 >= 400:
		MOV_X *= -1
	if YY <=0 or YY + 80 >= 600:
		MOV_Y *= -1

		
	pygame.draw.rect(PANTALLA, ROJO, (XX, YY, 80, 80))
	pygame.display.flip()

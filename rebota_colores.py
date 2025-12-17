import pygame, sys
import random
pygame.init()

# VENTANA DE 400 POR 400 CON FONDO NEGRO
PANTALLA = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Cuadrado que rebota")

# colores
ROJO = (255, 0, 0)
AZUL = (0, 0, 255)
CIAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
VERDE = (0, 255, 0)
AMARILLO = (255, 255, 0)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

COLORES = [ROJO, AZUL, CIAN, MAGENTA, VERDE, AMARILLO, BLANCO, NEGRO]

def cambiar_color():
	return random.choice(COLORES)
	
clock = pygame.time.Clock()

# posicion inicial por eje
XX = 300
YY = 300

# velocidad de movimiento por eje
MOV_X = 3
MOV_Y = 3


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
	
	rebota = False
	
	if XX <= 0 or XX + 80 >= 400:
		MOV_X *= -1
		rebota = True
		
	if YY <=0 or YY + 80 >= 600:
		MOV_Y *= -1
		rebota = True
		
	if rebota:
		ROJO = cambiar_color()

		
	pygame.draw.rect(PANTALLA, ROJO, (XX, YY, 80, 80))
	pygame.display.flip()

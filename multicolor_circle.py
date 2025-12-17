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

color_actual = ROJO

COLORES = [ROJO, AZUL, CIAN, MAGENTA, VERDE, AMARILLO, BLANCO, NEGRO]

# color aleatorio
def cambiar_color():
	return random.choice(COLORES)
	
clock = pygame.time.Clock()

# posicion inicial por eje
XX = 300
YY = 300

# velocidad de movimiento por eje
MOV_X = 3
MOV_Y = 3

# velocidad por color
VELOCIDADES = {
	ROJO : 3,
	AZUL : 1,
	CIAN : 2,
	MAGENTA : 3.5,
	VERDE : 4,
	AMARILLO : 4.5,
	BLANCO : 5,
	NEGRO : 0.1
}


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
	
	# cambiar de color cuando rebota
	rebota = False
	
	if XX <= 0 or XX + 80 >= 400:
		MOV_X *= -1
		rebota = True
		XX = max(0, min(400 - 80, XX))
		
	if YY <=0 or YY + 80 >= 600:
		MOV_Y *= -1
		rebota = True
		YY = max(0, min(600 - 80, YY))
	
	# cambiar de velocidad segun color		
	if rebota:
		color_actual = cambiar_color()
		velocidad = VELOCIDADES[color_actual]
		MOV_X = velocidad if MOV_X > 0 else -velocidad
		MOV_Y = velocidad if MOV_Y > 0 else -velocidad

	# dibujar cuadrado	
	#pygame.draw.rect(PANTALLA, color_actual, (XX, YY, 80, 80, 10))
	
	# CIRCULO
	pygame.draw.circle(PANTALLA, color_actual, (XX, YY), 80)


	pygame.display.flip()

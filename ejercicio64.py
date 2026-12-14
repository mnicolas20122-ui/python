import pygame
import sys

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
rellotge = pygame.time.Clock()

ruta = "/home/cicles/AO/Tasca11/"
fons = pygame.transform.scale(pygame.image.load(ruta + "fons.png"), (800, 600))
paleta_img = pygame.transform.scale(pygame.image.load(ruta + "paleta.png"), (100, 20))
pilota_img = pygame.transform.scale(pygame.image.load(ruta + "pilota.png"), (20, 20))
bloc_img = pygame.transform.scale(pygame.image.load(ruta + "bloc.png"), (70, 20))

paleta = pygame.Rect(350, 550, 100, 20)
pilota = pygame.Rect(390, 520, 20, 20)
vx, vy = 4, -4
jugant = False

blocs = []
for f in range(3):
    for c in range(10):
        blocs.append(pygame.Rect(20 + c * 76, 40 + f * 30, 70, 20))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            jugant = True

    tecles = pygame.key.get_pressed()
    if tecles[pygame.K_LEFT] and paleta.left > 0:
        paleta.x -= 6
    if tecles[pygame.K_RIGHT] and paleta.right < 800:
        paleta.x += 6

    if jugant:
        pilota.x += vx
        pilota.y += vy

        if pilota.left <= 0 or pilota.right >= 800:
            vx = -vx
        if pilota.top <= 0:
            vy = -vy
        if pilota.colliderect(paleta):
            vy = -vy

        for b in blocs[:]:
            if pilota.colliderect(b):
                blocs.remove(b)
                vy = -vy
                break

        if pilota.bottom >= 600:
            jugant = False
            pilota.topleft = (390, 520)

    pantalla.blit(fons, (0, 0))
    pantalla.blit(paleta_img, paleta)
    pantalla.blit(pilota_img, pilota)
    for b in blocs:
        pantalla.blit(bloc_img, b)

    pygame.display.flip()
    rellotge.tick(60)

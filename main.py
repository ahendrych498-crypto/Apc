import pygame
import random

pygame.init()
okno = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
obrazek_rect = pygame.Rect(0, 0, 150, 40)
obrazek_rect.center = okno.get_rect().center

# Výchozí písmo Pygame (funguje spolehlivě na Androidu)
pismo = pygame.font.Font(None, 70)

zivoty = 3
konec_rect = pygame.Rect(0, 0, 120, 80)
score = 0
paad = pygame.Rect(100, -50, 45, 45)
rychlost = 8

beh = True
while beh:
    sirka, vyska = okno.get_size()
    konec_rect.topleft = (sirka - 150, 40)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            beh = False

        if e.type == pygame.VIDEORESIZE:
            okno = pygame.display.set_mode((e.w, e.h), pygame.FULLSCREEN)
            obrazek_rect.center = (e.w // 2, e.h // 2)

        if e.type == pygame.MOUSEBUTTONDOWN:
            if konec_rect.collidepoint(e.pos):
                beh = False

    # Pohyb za prstem
    if pygame.mouse.get_pressed()[0]:
        mx, my = pygame.mouse.get_pos()
        obrazek_rect.centerx += (mx - obrazek_rect.centerx) * 0.2

    obrazek_rect.clamp_ip(pygame.Rect(0, 0, sirka, vyska))
    obrazek_rect.centery = int(vyska // 1.09)
    
    # Pohyb a chycení padajícího obdélníčku
    paad.y += rychlost
    if obrazek_rect.colliderect(paad):
        paad.y = -50
        paad.x = random.randint(20, max(25, sirka - 65))
        score += 1
    if paad.top > vyska:
        paad.y = -50
        paad.x = random.randint(20, max(25, sirka - 65))
        zivoty -= 1
        if zivoty <= 0:
            beh = False

    # Příprava textů (bílou barvou vedle sebe)
    text_surface = pismo.render(f"Skore: {score}", True, (255, 255, 255))
    text_rect = text_surface.get_rect(topleft=(20, 20))
    
    zivoty_surface = pismo.render(f"Zivoty: {zivoty}", True, (255, 255, 255))
    zivoty_rect = zivoty_surface.get_rect(topleft=(text_rect.right + 60, 20))

    # Vykreslení
    okno.fill((0, 0, 0))
    pygame.draw.rect(okno, (50, 160, 255), obrazek_rect, border_radius=20)
    pygame.draw.rect(okno, (255, 210, 40), paad, border_radius=10)
    pygame.draw.rect(okno, (220, 40, 60), konec_rect, border_radius=15)
    okno.blit(text_surface, text_rect)
    okno.blit(zivoty_surface, zivoty_rect)
    pygame.display.flip()
    clock.tick(60)

okno.fill((0, 0, 0))
vysledek = pismo.render(f"Skore: {score}", True, (255, 255, 255))
okno.blit(vysledek, vysledek.get_rect(center=okno.get_rect().center))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()

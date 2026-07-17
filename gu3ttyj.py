import pygame

pygame.init()
a = pygame.display.set_mode((400, 300))
c = pygame.time.Clock()

class X(pygame.sprite.Sprite):
    def __init__(self, x, y, clr):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(clr)
        self.rect = self.image.get_rect(topleft=(x, y))

v = X(100, 125, (255, 0, 0))
n = X(250, 125, (0, 0, 255))
k = pygame.sprite.Group(v, n)

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    p = pygame.key.get_pressed()
    if p[pygame.K_LEFT]: v.rect.x -= 5
    if p[pygame.K_RIGHT]: v.rect.x += 5
    if p[pygame.K_UP]: v.rect.y -= 5
    if p[pygame.K_DOWN]: v.rect.y += 5

    a.fill((0, 0, 0))
    k.draw(a)
    pygame.display.flip()
    c.tick(60)

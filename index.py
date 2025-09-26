import pygame

pygame.init()


WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Game Screen")


WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
font = pygame.font.SysFont("Arial", 36)


running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    title = font.render("Welcome to My First Game!", True, BLUE)
    screen.blit(title, (120, 150))

    pygame.display.flip()

pygame.quit()

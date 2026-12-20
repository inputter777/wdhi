
import pygame
import sys
import os
import random
from pygame.locals import QUIT, MOUSEBUTTONDOWN

pygame.init()
pygame.mixer.init()

BASE = getattr(
    sys,
    "_MEIPASS",
    os.path.dirname(os.path.abspath(__file__))
)

def resource(path):
    return os.path.join(BASE, path)

SURFACE = pygame.display.set_mode((400, 300))
FPSCLOCK = pygame.time.Clock()

pygame.display.set_caption("wdhi")

def main():
    wdhi = pygame.mixer.Sound(resource("files/wdhi.mp3"))
    em = pygame.image.load(resource("files/wdhi.jpg")).convert_alpha()

    mp = (0, 0)
    sh = 0

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == MOUSEBUTTONDOWN:
                mp = event.pos

                if 128 < mp[0] < 272 and 87 < mp[1] < 213:
                    wdhi.play()
                    sh = 50

        SURFACE.fill((255, 255, 255))

        x = random.randint(128 - sh, 128 + sh)
        y = random.randint(87 - sh, 87 + sh)

        SURFACE.blit(em, (x, y))

        if sh > 0:
            sh -= 1

        pygame.display.update()
        FPSCLOCK.tick(50)


if __name__ == "__main__":
    main()

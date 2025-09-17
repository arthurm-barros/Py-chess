import pygame
from pygame.locals import *
from tabuleiro import Tabuleiro

pygame.init()

TAMANHO_CASAS = 64

tela = pygame.display.set_mode((TAMANHO_CASAS * 8, TAMANHO_CASAS * 8))
pygame.display.set_caption('Py Chess')

tabuleiro = Tabuleiro(TAMANHO_CASAS, tela)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    
    tabuleiro.desenhar()

    pygame.display.flip()
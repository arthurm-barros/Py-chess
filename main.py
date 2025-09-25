import pygame
from pygame.locals import *
from tabuleiro import Tabuleiro

pygame.init()

TAMANHO_CASAS = 64

tela = pygame.display.set_mode((TAMANHO_CASAS * 8, TAMANHO_CASAS * 8))
pygame.display.set_caption('Py Chess')

grupo_sprites = pygame.sprite.Group()
tabuleiro = Tabuleiro(TAMANHO_CASAS, tela, grupo_sprites)

jogador_turno = 'branco'

while True:
    posicao_cursor = pygame.mouse.get_pos()

    for casa in tabuleiro.casas:
        if pygame.Rect(casa['posicao'][0], casa['posicao'][1], TAMANHO_CASAS, TAMANHO_CASAS).collidepoint(posicao_cursor):
            casa_cursor = casa['nome']

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        elif event.type == MOUSEBUTTONDOWN:
            if event.button == 3:
                for casa in tabuleiro.casas:
                    retangulo_casa = pygame.Rect(casa['posicao'][0], casa['posicao'][1], TAMANHO_CASAS, TAMANHO_CASAS)
                    if retangulo_casa.collidepoint(posicao_cursor):
                        casa['selecionada'] = not casa['selecionada']

            elif event.button == 1:
                for casa in tabuleiro.casas:
                    casa['selecionada'] = False
    
    tabuleiro.desenhar()

    grupo_sprites.draw(tela)

    pygame.display.flip()
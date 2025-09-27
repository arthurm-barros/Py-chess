import pygame
from pygame.locals import *
from tabuleiro import Tabuleiro

pygame.init()

TAMANHO_CASAS = 64

tela = pygame.display.set_mode((TAMANHO_CASAS * 8, TAMANHO_CASAS * 8))
pygame.display.set_caption('Py Chess')

grupo_sprites = pygame.sprite.Group()
tabuleiro = Tabuleiro(TAMANHO_CASAS, tela, grupo_sprites)

peca_selecionada = None
jogador_turno = 'branco'

relogio = pygame.time.Clock()
QPS = 340

while True:
    relogio.tick(QPS)
    posicao_cursor = pygame.mouse.get_pos()

    for casa in tabuleiro.casas:
        if pygame.Rect(casa['posicao'][0], casa['posicao'][1], TAMANHO_CASAS, TAMANHO_CASAS).collidepoint(posicao_cursor):
            casa_cursor = casa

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

                if casa_cursor['peca']:
                    if casa_cursor['peca'].cor == jogador_turno:
                        peca_selecionada = casa_cursor['peca']
                    elif peca_selecionada:
                        retorno = peca_selecionada.mover(casa_cursor['nome'])

                        if retorno:
                            jogador_turno = 'branco' if jogador_turno == 'preto' else 'preto'

                elif peca_selecionada:
                    retorno = peca_selecionada.mover(casa_cursor['nome'])
                    peca_selecionada = None

                    if retorno:
                        jogador_turno = 'branco' if jogador_turno == 'preto' else 'preto'
    
    tabuleiro.desenhar()

    grupo_sprites.draw(tela)
    grupo_sprites.update()

    jogador_turno = 'branco'

    pygame.display.flip()
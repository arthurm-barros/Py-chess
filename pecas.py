import pygame
from tabuleiro import Tabuleiro

class Peca(pygame.sprite.Sprite):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface, x_imagem: int) -> None:
        self.cor = cor
        self.tamanho_casas = tamanho_casas
        self.tela = tela

        self.tabuleiro = Tabuleiro(self.tamanho_casas, self.tela)
        self.casa = self.tabuleiro.obter_casa(nome_casa)

        self.conjunto_imagens = pygame.image.load('imagens.png')
        self.image = self.conjunto_imagens.subsurface((0, 32 * x_imagem), (32, 32))

        self.rect = self.image.get_rect()
        self.rect.centerx = self.casa['posicao'][0] + self.tamanho_casas / 2
        self.rect.centery = self.casa['posicao'][1] + self.tamanho_casas / 2
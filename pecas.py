import pygame
from tabuleiro import Tabuleiro

class Peca(pygame.sprite.Sprite):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface, x_imagem: int) -> None:
        super().__init__()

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


class Peao(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 0)

        self.selecionado = False


class Torre(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 1)

        self.selecionado = False


class Cavalo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 2)

        self.selecionado = False


class Bispo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 3)

        self.selecionado = False


class Dama(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 4)

        self.selecionado = False


class Rei(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tela: pygame.Surface) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, tela, 5)

        self.selecionado = False
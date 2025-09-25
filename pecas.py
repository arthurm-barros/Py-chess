import pygame

class Peca(pygame.sprite.Sprite):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, x_imagem: int, tabuleiro) -> None:
        super().__init__()

        self.cor = cor
        self.tamanho_casas = tamanho_casas
        self.tabuleiro = tabuleiro

        self.selecionado = False

        self.casa = self.tabuleiro.obter_casa(nome_casa)
        self.casa['peca'] = self

        self.conjunto_imagens = pygame.image.load('imagens.png')
        self.image = self.conjunto_imagens.subsurface((32 * x_imagem, 0), (32, 32))

        self.rect = self.image.get_rect()
        self.rect.centerx = self.casa['posicao'][0] + self.tamanho_casas / 2
        self.rect.centery = self.casa['posicao'][1] + self.tamanho_casas / 2


class Peao(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 0, tabuleiro)

        self.moveu = False

    def mover(self, nome_nova_casa: str) -> None:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)
        
        # Captura
        if nova_casa['peca']:
            if nova_casa['coluna'] == self.casa['coluna'] - 1 and abs(nova_casa['coluna'] - self.casa['coluna']) == 1:
                nova_casa['peca'].kill()
                nova_casa['peca'] = self
                self.casa = nova_casa

        # Lance normal
        else:
            if nova_casa['coluna'] == self.casa['coluna']:
                if nova_casa['linha'] == self.casa['linha'] - 1:
                    nova_casa['peca'] = self
                    self.casa = nova_casa

                elif nova_casa['linha'] == self.casa['linha'] - 2 and not self.moveu:
                    nova_casa['peca'] = self
                    self.casa = nova_casa


class Torre(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 1, tabuleiro)


class Cavalo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 2, tabuleiro)


class Bispo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 3, tabuleiro)


class Dama(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 4, tabuleiro)


class Rei(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 5, tabuleiro)
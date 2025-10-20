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
        self.image = self.conjunto_imagens.subsurface((33 * x_imagem, ['branco', 'preto'].index(self.cor) * 33), (33, 33))
        self.image = pygame.transform.scale(self.image, (54, 54))

        self.rect = self.image.get_rect()
        self.rect.centerx = self.casa['posicao'][0] + self.tamanho_casas / 2
        self.rect.centery = self.casa['posicao'][1] + self.tamanho_casas / 2

        self.destino = None
        self.VELOCIDADE = 16
        self.obter_centro_casa = lambda casa: (casa['posicao'][0] + self.tamanho_casas / 2, casa['posicao'][1] + self.tamanho_casas / 2)

    def update(self) -> None:
        if self.destino:
            if self.rect.centery > self.destino[1]:
                self.rect.centery -= self.VELOCIDADE
            elif self.rect.centery < self.destino[1]:
                self.rect.centery += self.VELOCIDADE

            if self.rect.centerx > self.destino[0]:
                self.rect.centerx -= self.VELOCIDADE
            elif self.rect.centerx < self.destino[0]:
                self.rect.centerx += self.VELOCIDADE

            if self.rect.center == self.destino:
                self.destino = None

    def atualizar_adr_peoes(self) -> None:
        for peca in list(filter(lambda peca: hasattr(peca, 'avanco_duplo_recente'), self.tabuleiro.pecas)):
            peca.avanco_duplo_recente = False
import pygame
import pygame.font

class Tabuleiro:
    def __init__(self, tamanho: int, tela: pygame.Surface) -> None:
        self.tamanho = tamanho
        self.tela = tela

        self.LINHAS = self.COLUNAS = 8
        self.COR1 = pygame.Color(255, 255, 255)
        self.COR2 = pygame.Color(67, 36, 0)

    def adicionar_texto(self, texto: str, posicao: tuple[int, int], cor: pygame.Color) -> None:
        fonte = pygame.font.SysFont('arial', 14, False, False)
        texto = fonte.render(texto, True, cor)
        self.tela.blit(texto, posicao)

    def desenhar(self) -> None:
        for linha in range(self.LINHAS):
            for coluna in range(self.COLUNAS):
                cor = self.COR1 if (linha + coluna) % 2 == 0 else self.COR2
                x = coluna * self.tamanho
                y = linha * self.tamanho

                pygame.draw.rect(self.tela, cor, (x, y, self.tamanho, self.tamanho))

        for y in range(self.LINHAS):
            cor = self.COR2 if y % 2 == 0 else self.COR1
            self.adicionar_texto(str(8 - y), (4, self.tamanho * y + 4), cor)

        for x in range(self.COLUNAS):
            cor = self.COR1 if x % 2 == 0 else self.COR2
            self.adicionar_texto('abcdefgh'[x], (self.tamanho * x + 4, self.tela.get_height() - 19), cor)
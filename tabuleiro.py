import pygame
from pecas import (
    Peao,
    Torre,
    Cavalo,
    Bispo,
    Dama,
    Rei
)

class Tabuleiro:
    def __init__(self, tamanho: int, tela: pygame.Surface, grupo_sprites: pygame.sprite.Group) -> None:
        pygame.init()

        self.tamanho = tamanho
        self.tela = tela
        self.grupo_sprites = grupo_sprites

        self.LINHAS = self.COLUNAS = 8

        self.COR1 = pygame.Color(255, 255, 255) # Casas claras
        self.COR2 = pygame.Color(67, 36, 0) # Casas escuras
        self.COR3 = pygame.Color(0, 127, 139) # Casas claras selecionadas
        self.COR4 = pygame.Color(0, 101, 111) # Casas escuras selecionadas

        self.casas = []
        self.pecas = []

        for linha in range(self.LINHAS):
            for coluna in range(self.COLUNAS):
                cor = 'clara' if (linha + coluna) % 2 == 0 else 'escura'
                x = coluna * self.tamanho
                y = linha * self.tamanho

                self.casas.append({
                    'nome': f'{"abcdefgh"[coluna]}{8 - linha}',
                    'cor': cor,
                    'posicao': (x, y),
                    'selecionada': False
                })

        self.inicializar()

    def adicionar_texto(self, texto: str, posicao: tuple[int, int], cor: pygame.Color) -> None:
        fonte = pygame.font.SysFont('arial', 14, False, False)
        texto = fonte.render(texto, True, cor)
        self.tela.blit(texto, posicao)

    def obter_casa(self, nome: str) -> None:
        for casa in self.casas:
            if casa['nome'] == nome:
                return casa
            
        raise Exception(f'O tabuleiro não possui uma casa chamada {nome}')
    
    def inicializar(self) -> None:
        # Peões
        for coluna in range(self.COLUNAS):
            b = Peao('branco', f'{"abcdefgh"[coluna]}2', self.tamanho, self)
            self.pecas.append(b)
            self.grupo_sprites.add(b)

            p = Peao('preto', f'{"abcdefgh"[coluna]}7', self.tamanho, self)
            self.pecas.append(p)
            self.grupo_sprites.add(p)

        # Torres
        for linha in [1, 8]:
            b = Torre('branco', f'a{linha}', self.tamanho, self)
            self.casas.append(b)
            self.grupo_sprites.add(b)

            p = Torre('preto', f'h{linha}', self.tamanho, self)
            self.casas.append(p)
            self.grupo_sprites.add(p)

    def desenhar(self) -> None:
        for casa in self.casas:
            if casa['cor'] == 'clara':
                if casa['selecionada']:
                    cor = self.COR3
                else:
                    cor = self.COR1

            elif casa['cor'] == 'escura':
                if casa['selecionada']:
                    cor = self.COR4
                else:
                    cor = self.COR2

            pygame.draw.rect(self.tela, cor, (casa['posicao'][0], casa['posicao'][1], self.tamanho, self.tamanho))

        for y in range(self.LINHAS):
            cor = self.COR2 if y % 2 == 0 else self.COR1
            self.adicionar_texto(str(8 - y), (4, self.tamanho * y + 4), cor)

        for x in range(self.COLUNAS):
            cor = self.COR1 if x % 2 == 0 else self.COR2
            self.adicionar_texto('abcdefgh'[x], (self.tamanho * x + 4, self.tela.get_height() - 19), cor)
import pygame
from pecas.peao import Peao
from pecas.torre import Torre
from pecas.cavalo import Cavalo
from pecas.bispo import Bispo
from pecas.dama import Dama
from pecas.rei import Rei

class Tabuleiro:
    def __init__(self, tamanho: int, tela: pygame.Surface, grupo_sprites: pygame.sprite.Group) -> None:
        pygame.init()

        self.tamanho = tamanho
        self.tela = tela
        self.grupo_sprites = grupo_sprites

        self.LINHAS = self.COLUNAS = 8

        self.COR1 = pygame.Color(255, 255, 255) # Casas claras
        self.COR2 = pygame.Color(110, 56, 0) # Casas escuras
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
                    'coluna': coluna,
                    'linha': linha,
                    'selecionada': False,
                    'peca': None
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
        for coluna in ['a', 'h']:
            b = Torre('branco', f'{coluna}1', self.tamanho, self)
            self.pecas.append(b)
            self.grupo_sprites.add(b)

            p = Torre('preto', f'{coluna}8', self.tamanho, self)
            self.pecas.append(p)
            self.grupo_sprites.add(p)

        # Cavalos
        for coluna in ['b', 'g']:
            b = Cavalo('branco', f'{coluna}1', self.tamanho, self)
            self.pecas.append(b)
            self.grupo_sprites.add(b)

            p = Cavalo('preto', f'{coluna}8', self.tamanho, self)
            self.pecas.append(p)
            self.grupo_sprites.add(p)

        # Bispos
        for coluna in ['c', 'f']:
            b = Bispo('branco', f'{coluna}1', self.tamanho, self)
            self.pecas.append(b)
            self.grupo_sprites.add(b)

            p = Bispo('preto', f'{coluna}8', self.tamanho, self)
            self.pecas.append(p)
            self.grupo_sprites.add(p)

        # Damas
        bama_branca = Dama('branco', f'd1', self.tamanho, self)
        self.pecas.append(bama_branca)
        self.grupo_sprites.add(bama_branca)

        dama_preta = Dama('preto', f'd8', self.tamanho, self)
        self.pecas.append(dama_preta)
        self.grupo_sprites.add(dama_preta)

        # Reis
        rei_branco = Rei('branco', f'e1', self.tamanho, self)
        self.pecas.append(rei_branco)
        self.grupo_sprites.add(rei_branco)

        rei_preto = Rei('preto', f'e8', self.tamanho, self)
        self.pecas.append(rei_preto)
        self.grupo_sprites.add(rei_preto)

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
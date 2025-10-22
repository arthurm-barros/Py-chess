from .peca import Peca

class Bispo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 'bispo', tabuleiro)

    def mover(self, nome_nova_casa: str) -> bool:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)
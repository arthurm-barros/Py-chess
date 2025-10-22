from .peca import Peca

class Rei(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 'rei', tabuleiro)

        self.moveu = self.em_xeque = False 
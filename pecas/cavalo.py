from .peca import Peca

class Cavalo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 'cavalo', tabuleiro)

    def mover(self, nome_nova_casa: str) -> bool:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)

        if nova_casa['peca'] == None or nova_casa['peca'].cor != self.cor:
            if abs(nova_casa['coluna'] - self.casa['coluna']) == 1 and abs(nova_casa['linha'] - self.casa['linha']) == 2:
                if nova_casa['peca']:
                    nova_casa['peca'].kill()

                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)

                self.atualizar_adr_peoes()
                return True

            if abs(nova_casa['coluna'] - self.casa['coluna']) == 2 and abs(nova_casa['linha'] - self.casa['linha']) == 1:
                if nova_casa['peca']:
                    nova_casa['peca'].kill()

                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)

                self.atualizar_adr_peoes()
                return True
            
            return False
        
        return False
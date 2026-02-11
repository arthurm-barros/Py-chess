from .peca import Peca

class Torre(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 'torre', tabuleiro)

        self.moveu = False

    def mover(self, nome_nova_casa: str) -> bool:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)

        # Movimento vertical
        if nova_casa['coluna'] == self.casa['coluna'] and nova_casa['linha'] != self.casa['linha']:
            for n in range(min([int(nova_casa['nome'][1]), int(self.casa['nome'][1])]) + 1, max([int(nova_casa['nome'][1]), int(self.casa['nome'][1])])):
                if self.tabuleiro.obter_casa(f'{self.casa["nome"][0]}{n}')['peca']:
                    break

            else:
                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)
                self.moveu = True

                self.atualizar_adr_peoes()
                return True
            
        # Movimento horizontal
        elif nova_casa['linha'] == self.casa['linha'] and nova_casa['coluna'] != self.casa['coluna']:
            for n in range(min('abcdefgh'.find(nova_casa['nome'][0]) + 1, 'abcdefgh'.find(self.casa['nome'][0]) + 1) + 1,
                           max('abcdefgh'.find(nova_casa['nome'][0]) + 1, 'abcdefgh'.find(self.casa['nome'][0]) + 1)):
                if self.tabuleiro.obter_casa(f'{"abcdefgh"[n - 1]}{self.casa["nome"][1]}')['peca']:
                    break

            else:
                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)
                self.moveu = True

                self.atualizar_adr_peoes()
                return True
            
        return False
from .peca import Peca

class Peao(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 'peao', tabuleiro)

        self.moveu = False
        self.avanco_duplo_recente = False

    def mover(self, nome_nova_casa: str) -> bool:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)
        
        if self.cor == 'branco':
            # Captura normal
            if nova_casa['peca']:
                if nova_casa['linha'] == self.casa['linha'] - 1 and abs(nova_casa['coluna'] - self.casa['coluna']) == 1:
                    self.casa['peca'] = None
                    nova_casa['peca'].kill()
                    nova_casa['peca'] = self
                    self.casa = nova_casa

                    self.destino = self.obter_centro_casa(nova_casa)
                    self.moveu = True

                    if self.casa['nome'][1] == '8':
                        pass
                        pass

                    self.atualizar_adr_peoes()
                    self.avanco_duplo_recente = False

                    return True
                
            else:
                # En passant
                # Para a direita
                if nova_casa['coluna'] - 1 == self.casa['coluna'] and nova_casa['linha'] == self.casa['linha'] - 1:
                    casa_lateral = self.tabuleiro.obter_casa(f'{"abcdefgh"[self.casa['coluna'] + 1]}{8 - self.casa['linha']}')
                    if casa_lateral['peca'] and casa_lateral['peca'].cor != self.cor and casa_lateral['peca'].avanco_duplo_recente:
                        casa_lateral['peca'].kill()
                        casa_lateral['peca'] = None

                        self.casa['peca'] = None
                        nova_casa['peca'] = self
                        self.casa = nova_casa

                        self.destino = self.obter_centro_casa(self.casa)
                        self.moveu = True

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                # Para a esquerda
                if nova_casa['coluna'] + 1 == self.casa['coluna'] and nova_casa['linha'] == self.casa['linha'] - 1:
                    casa_lateral = self.tabuleiro.obter_casa(f'{"abcdefgh"[self.casa['coluna'] - 1]}{8 - self.casa['linha']}')
                    if casa_lateral['peca'] and casa_lateral['peca'].cor != self.cor and casa_lateral['peca'].avanco_duplo_recente:
                        casa_lateral['peca'].kill()
                        casa_lateral['peca'] = None

                        self.casa['peca'] = None
                        self.casa = nova_casa
                        self.casa['peca'] = self

                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                if nova_casa['coluna'] == self.casa['coluna']:
                    # Lance normal
                    if nova_casa['linha'] == self.casa['linha'] - 1:
                        self.casa['peca'] = None
                        nova_casa['peca'] = self
                        self.casa = nova_casa
                        
                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        if self.casa['nome'][1] == '8':
                            pass

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                    # Avanço de duas casas
                    elif nova_casa['linha'] == self.casa['linha'] - 2 and not self.moveu:
                        self.casa['peca'] = None
                        nova_casa['peca'] = self
                        self.casa = nova_casa
                        
                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        if self.casa['nome'][1] == '8':
                            pass

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = True

                        return True

        elif self.cor == 'preto':
            # Captura normal
            if nova_casa['peca']:
                if nova_casa['linha'] == self.casa['linha'] + 1 and abs(nova_casa['coluna'] - self.casa['coluna']) == 1:
                    nova_casa['peca'].kill()
                    nova_casa['peca'] = self
                    self.casa['peca'] = None
                    self.casa = nova_casa

                    self.destino = self.obter_centro_casa(nova_casa)
                    self.moveu = True

                    if self.casa['nome'][1] == '1':
                        pass

                    self.atualizar_adr_peoes()
                    self.avanco_duplo_recente = False

                    return True

            else:
                # En passant
                # Para a direita
                if nova_casa['coluna'] - 1 == self.casa['coluna'] and nova_casa['linha'] == self.casa['linha'] + 1:
                    casa_lateral = self.tabuleiro.obter_casa(f'{"abcdefgh"[self.casa['coluna'] + 1]}{8 - self.casa['linha']}')
                    if casa_lateral['peca'] and casa_lateral['peca'].cor != self.cor and casa_lateral['peca'].avanco_duplo_recente:
                        casa_lateral['peca'].kill()
                        casa_lateral['peca'] = None

                        self.casa['peca'] = None
                        nova_casa['peca'] = self
                        self.casa = nova_casa

                        self.destino = self.obter_centro_casa(self.casa)
                        self.moveu = True

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                # Para a esquerda
                if nova_casa['coluna'] + 1 == self.casa['coluna'] and nova_casa['linha'] == self.casa['linha'] + 1:
                    casa_lateral = self.tabuleiro.obter_casa(f'{"abcdefgh"[self.casa['coluna'] - 1]}{8 - self.casa['linha']}')
                    if casa_lateral['peca'] and casa_lateral['peca'].cor != self.cor and casa_lateral['peca'].avanco_duplo_recente:
                        casa_lateral['peca'].kill()
                        casa_lateral['peca'] = None

                        self.casa['peca'] = None
                        self.casa = nova_casa
                        self.casa['peca'] = self

                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                # Lance normal
                if nova_casa['coluna'] == self.casa['coluna']:
                    if nova_casa['linha'] == self.casa['linha'] + 1:
                        nova_casa['peca'] = self
                        self.casa['peca'] = None
                        self.casa = nova_casa
                        
                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        if self.casa['nome'][1] == '1':
                            pass

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = False

                        return True

                    # Avanço de duas casas
                    elif nova_casa['linha'] == self.casa['linha'] + 2 and not self.moveu:
                        nova_casa['peca'] = self
                        self.casa['peca'] = None
                        self.casa = nova_casa
                        
                        self.destino = self.obter_centro_casa(nova_casa)
                        self.moveu = True

                        if self.casa['nome'][1] == '1':
                            pass

                        self.atualizar_adr_peoes()
                        self.avanco_duplo_recente = True

                        return True
                    
        return False
    
    def promover(self, classe_peca: type) -> None:
        nova_peca = classe_peca(self.cor, self.casa['nome'], self.tamanho_casas, self.tabuleiro)
        self.tabuleiro.pecas.append(nova_peca)
        self.tabuleiro.grupo_sprites.add(nova_peca)

        self.kill()
        del self
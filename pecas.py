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
        for peca in list(filter(lambda peca: isinstance(peca, Peao), self.tabuleiro.pecas)):
            peca.avanco_duplo_recente = False

class Peao(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 5, tabuleiro)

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
                        self.promover(Dama)

                    self.atualizar_adr_peoes()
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
                            self.promover(Dama)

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
                            self.promover(Dama)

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
                        self.promover(Dama)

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
                            self.promover(Dama)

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
                            self.promover(Dama)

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


class Torre(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 4, tabuleiro)

        self.moveu = False

    def mover(self, nome_nova_casa: str) -> bool:
        nova_casa = self.tabuleiro.obter_casa(nome_nova_casa)

        # Movimento vertical
        if nova_casa['coluna'] == self.casa['coluna'] and nova_casa['linha'] != self.casa['linha']:
            for n in range(min([int(nova_casa['nome'][1]), int(self.casa['nome'][1])]) + 1, max([int(nova_casa['nome'][1]), int(self.casa['nome'][1])])):
                if self.tabuleiro.obter_casa(f'{self.casa['nome'][0]}{n}')['peca']:
                    break

            else:
                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)
                self.moveu = True

                return True
            
        # Movimento horizontal
        elif nova_casa['linha'] == self.casa['linha'] and nova_casa['coluna'] != self.casa['coluna']:
            for n in range(min('abcdefgh'.find(nova_casa['nome'][0]) + 1, 'abcdefgh'.find(self.casa['nome'][0]) + 1) + 1,
                           max('abcdefgh'.find(nova_casa['nome'][0]) + 1, 'abcdefgh'.find(self.casa['nome'][0]) + 1)):
                if self.tabuleiro.obter_casa(f'{"abcdefgh"[n - 1]}{self.casa['nome'][1]}')['peca']:
                    break

            else:
                nova_casa['peca'] = self
                self.casa['peca'] = None
                self.casa = nova_casa

                self.destino = self.obter_centro_casa(nova_casa)
                self.moveu = True

                return True
            
        return False


class Cavalo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 3, tabuleiro)


class Bispo(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 2, tabuleiro)


class Dama(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 1, tabuleiro)


class Rei(Peca):
    def __init__(self, cor: str, nome_casa: str, tamanho_casas: int, tabuleiro) -> None:
        super().__init__(cor, nome_casa, tamanho_casas, 0, tabuleiro)

        self.moveu = self.em_xeque = False 
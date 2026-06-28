import pygame
import sys
from const import *
from assets_manager import Assets
from sprites import Jogador, RaioLaser, Inimigo, EfeitoVisual


class Game:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO_JOGO)
        self.relogio = pygame.time.Clock()

        # Instancia nosso gerenciador profissional de mídias
        self.assets = Assets()
        self.assets.tocar_musica_fundo()

        # Estados do Jogo
        self.MENU = 0
        self.JOGANDO = 1
        self.FIM_DE_JOGO = 2
        self.estado_atual = self.MENU

        # Variáveis de Controle
        self.pontuacao = 0
        self.vidas = VIDAS_INICIAIS
        self.resultado_final_texto = ""
        self.quantidade_inimigos_atual = 2
        self.tempo_inicio_partida = 0
        self.ultimo_incremento_tempo = 0

        # Inicialização dos grupos de Renderização
        self.sprites_jogadores = pygame.sprite.Group()
        self.sprites_inimigos = pygame.sprite.Group()
        self.sprites_laser = pygame.sprite.Group()
        self.sprites_efeitos = pygame.sprite.Group()

        self.jogador = Jogador(self.assets.jogador)
        self.sprites_jogadores.add(self.jogador)

    def resetar_jogo(self):
        self.pontuacao = 0
        self.vidas = VIDAS_INICIAIS
        self.estado_atual = self.JOGANDO
        self.quantidade_inimigos_atual = 2

        self.tempo_inicio_partida = pygame.time.get_ticks()
        self.ultimo_incremento_tempo = self.tempo_inicio_partida

        self.sprites_inimigos.empty()
        self.sprites_laser.empty()
        self.sprites_efeitos.empty()

        for _ in range(self.quantidade_inimigos_atual):
            self.sprites_inimigos.add(Inimigo(self.assets.inimigo))

        self.jogador.rect.centerx = LARGURA // 2
        self.jogador.rect.bottom = ALTURA - 20

    def processar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if self.estado_atual == self.MENU and evento.key == pygame.K_SPACE:
                    self.resetar_jogo()
                elif self.estado_atual == self.FIM_DE_JOGO and evento.key == pygame.K_SPACE:
                    self.estado_atual = self.MENU

    def atualizar_logica(self):
        tempo_atual = pygame.time.get_ticks()

        if self.estado_atual == self.JOGANDO:
            # Controle Dinâmico do Laser Contínuo
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_SPACE]:
                self.sprites_laser.empty()
                self.sprites_laser.add(RaioLaser(self.jogador, self.assets.tiro))
            else:
                self.sprites_laser.empty()

            # Atualização dos Sprites
            self.sprites_jogadores.update()
            self.sprites_laser.update()
            self.sprites_inimigos.update()
            self.sprites_efeitos.update()

            # Progressão de Dificuldade Dinâmica (A cada 10 segundos adiciona inimigo)
            if tempo_atual - self.ultimo_incremento_tempo >= 10000:
                self.ultimo_incremento_tempo = tempo_atual
                if len(self.sprites_inimigos) < 12:
                    self.sprites_inimigos.add(Inimigo(self.assets.inimigo))

            # Colisões: Laser vs Inimigos
            for laser in self.sprites_laser:
                colisoes = pygame.sprite.spritecollide(laser, self.sprites_inimigos, False)
                for inimigo in colisoes:
                    self.assets.som_explosao.play()
                    self.sprites_efeitos.add(
                        EfeitoVisual(inimigo.rect.centerx, inimigo.rect.centery, self.assets.explosoes, frame_rate=3))
                    inimigo.reiniciar_posicao()
                    self.pontuacao += 10

            # Colisões: Inimigo vs Jogador
            colisoes_nave = pygame.sprite.spritecollide(self.jogador, self.sprites_inimigos, False)
            for inimigo in colisoes_nave:
                self.assets.som_explosao.play()
                self.sprites_efeitos.add(
                    EfeitoVisual(inimigo.rect.centerx, inimigo.rect.centery, self.assets.explosoes, frame_rate=4))
                inimigo.reiniciar_posicao()
                self.vidas -= 1

            # Condições de Fim de Partida
            if self.vidas <= 0:
                self.resultado_final_texto = f"GAME OVER! Pontos obtidos: {self.pontuacao}"
                self.estado_atual = self.FIM_DE_JOGO
                self.sprites_laser.empty()
            elif self.pontuacao >= PONTUACAO_VITORIA:
                self.resultado_final_texto = f"VITÓRIA MILITAR! Score: {self.pontuacao} pontos!"
                self.estado_atual = self.FIM_DE_JOGO
                self.sprites_laser.empty()

    def renderizar_telas(self):
        if self.estado_atual == self.MENU:
            self.tela.blit(self.assets.fundo, (0, 0))
            self.tela.blit(self.assets.filtro_menu, (0, 0))

            t1 = self.assets.fonte_titulo.render(TITULO_JOGO.upper(), True, VERDE)
            t2 = self.assets.fonte_texto.render("MODOS DE PILOTAGEM", True, VERMELHO)
            t3 = self.assets.fonte_texto.render("[ Setas Laterais ] Mover Caça", True, BRANCO)
            t4 = self.assets.fonte_texto.render("[ Segurar Espaço ] Lançar Raio Laser ", True, BRANCO)
            t5 = self.assets.fonte_texto.render("PRESSIONE ESPAÇO PARA INICIAR A MISSÃO", True, VERDE)

            self.tela.blit(t1, (LARGURA // 2 - t1.get_width() // 2, 110))
            self.tela.blit(t2, (LARGURA // 2 - t2.get_width() // 2, 240))
            self.tela.blit(t3, (LARGURA // 2 - t3.get_width() // 2, 290))
            self.tela.blit(t4, (LARGURA // 2 - t4.get_width() // 2, 330))
            self.tela.blit(t5, (LARGURA // 2 - t5.get_width() // 2, 460))

        elif self.estado_atual == self.JOGANDO:
            self.tela.blit(self.assets.fundo, (0, 0))

            # Desenho com ordem de camadas de profundidade
            self.sprites_laser.draw(self.tela)
            self.sprites_inimigos.draw(self.tela)
            self.sprites_jogadores.draw(self.tela)
            self.sprites_efeitos.draw(self.tela)

            # Interface HUD
            hud_fundo = pygame.Surface((LARGURA, 50))
            hud_fundo.fill(PRETO)
            hud_fundo.set_alpha(150)
            self.tela.blit(hud_fundo, (0, 0))

            txt_vidas = self.assets.fonte_hud.render(f"INTEGRIDADE: {'♥ ' * self.vidas}", True, VERMELHO)
            self.tela.blit(txt_vidas, (20, 15))

            txt_pts = self.assets.fonte_hud.render(f"SCORE: {self.pontuacao:03d}", True, BRANCO)
            self.tela.blit(txt_pts, (LARGURA - txt_pts.get_width() - 20, 15))

            # Barra de Progresso Centralizada
            barra_max = 200
            progresso = min(self.pontuacao / PONTUACAO_VITORIA, 1.0)
            barra_atual = int(barra_max * progresso)
            pygame.draw.rect(self.tela, BRANCO, (LARGURA // 2 - barra_max // 2, 20, barra_max, 12), 1)
            if barra_atual > 0:
                pygame.draw.rect(self.tela, VERDE, (LARGURA // 2 - barra_max // 2 + 2, 22, barra_atual - 4, 8))

        elif self.estado_atual == self.FIM_DE_JOGO:
            self.tela.fill(PRETO)
            f1 = self.assets.fonte_titulo.render("CONCLUSÃO DA OPERAÇÃO", True, VERMELHO)
            f2 = self.assets.fonte_texto.render(self.resultado_final_texto, True, BRANCO)
            f3 = self.assets.fonte_texto.render("Pressione ESPAÇO para retornar à base", True, VERDE)

            self.tela.blit(f1, (LARGURA // 2 - f1.get_width() // 2, 180))
            self.tela.blit(f2, (LARGURA // 2 - f2.get_width() // 2, 280))
            self.tela.blit(f3, (LARGURA // 2 - f3.get_width() // 2, 400))

        pygame.display.flip()

    def run(self):
        # Loop central de execução do Game Engine
        while True:
            self.relogio.tick(FPS)
            self.processar_eventos()
            self.atualizar_logica()
            self.renderizar_telas()


if __name__ == "__main__":
    game = Game()
    game.run()
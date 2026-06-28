import pygame
import sys
from const import *


class Assets:
    def __init__(self):
        # Inicializa sistemas necessários para o carregamento
        pygame.font.init()
        pygame.mixer.init()

        try:
            # Imagens
            self.fundo = pygame.image.load(IMG_FUNDO).convert()
            self.fundo = pygame.transform.scale(self.fundo, (LARGURA, ALTURA))

            self.jogador = pygame.image.load(IMG_JOGADOR).convert_alpha()
            self.inimigo = pygame.image.load(IMG_INIMIGO).convert_alpha()
            self.tiro = pygame.image.load(IMG_TIRO).convert_alpha()

            # Lista de animações da explosão
            self.explosoes = [
                pygame.transform.scale(pygame.image.load(f"assets/image/shot3_exp{i}.png").convert_alpha(), (60, 60))
                for i in range(1, 5)
            ]

            # Áudios
            self.som_explosao = pygame.mixer.Sound(SND_EXPLOSAO)
            self.som_explosao.set_volume(0.4)

            # Fontes
            self.fonte_titulo = pygame.font.SysFont("Impact", 55)
            self.fonte_texto = pygame.font.SysFont("Arial", 22, bold=True)
            self.fonte_hud = pygame.font.SysFont("Courier New", 20, bold=True)

            # Filtro do Menu
            self.filtro_menu = pygame.Surface((LARGURA, ALTURA))
            self.filtro_menu.fill(PRETO)
            self.filtro_menu.set_alpha(190)

        except pygame.error as e:
            print(f"Erro fatal ao carregar mídias: {e}")
            sys.exit()

    def tocar_musica_fundo(self):
        try:
            pygame.mixer.music.load(SND_FUNDO)
            pygame.mixer.music.set_volume(0.25)
            pygame.mixer.music.play(-1)
        except pygame.error as e:
            print(f"Aviso: Não foi possível tocar a música de fundo: {e}")
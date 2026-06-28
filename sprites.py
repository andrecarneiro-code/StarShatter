import pygame
import random
from const import *


class Jogador(pygame.sprite.Sprite):
    def __init__(self, imagem_nave):
        super().__init__()
        self.image = pygame.transform.scale(imagem_nave, (60, 60))
        self.rect = self.image.get_rect()
        self.rect.centerx = LARGURA // 2
        self.rect.bottom = ALTURA - 20

    def update(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.rect.x -= VELOCIDADE_JOGADOR
        if teclas[pygame.K_RIGHT]:
            self.rect.x += VELOCIDADE_JOGADOR

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA:
            self.rect.right = LARGURA


class RaioLaser(pygame.sprite.Sprite):
    def __init__(self, jogador_nave, imagem_base_laser):
        super().__init__()
        self.jogador = jogador_nave
        self.imagem_base = imagem_base_laser
        self.largura_laser = 24
        self.update()

    def update(self):
        self.altura_total_laser = max(10, self.jogador.rect.top)
        self.image = pygame.transform.scale(self.imagem_base, (self.largura_laser, self.altura_total_laser))
        self.rect = self.image.get_rect()
        self.rect.centerx = self.jogador.rect.centerx
        self.rect.top = 0
        self.rect.bottom = self.jogador.rect.top


class Inimigo(pygame.sprite.Sprite):
    def __init__(self, imagem_inimigo):
        super().__init__()
        self.image = pygame.transform.rotate(pygame.transform.scale(imagem_inimigo, (50, 40)), 180)
        self.rect = self.image.get_rect()
        self.reiniciar_posicao()

    def reiniciar_posicao(self):
        self.rect.x = random.randint(0, LARGURA - self.rect.width)
        self.rect.y = random.randint(-150, -40)
        self.velocidade_y = random.randint(VELOCIDADE_MIN_INIMIGO, VELOCIDADE_MAX_INIMIGO)

    def update(self):
        self.rect.y += self.velocidade_y
        if self.rect.top > ALTURA:
            self.reiniciar_posicao()


class EfeitoVisual(pygame.sprite.Sprite):
    def __init__(self, x, y, lista_imagens, frame_rate=4):
        super().__init__()
        self.lista_imagens = lista_imagens
        self.index = 0
        self.image = self.lista_imagens[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.frame_rate = frame_rate
        self.contador_frames = 0

    def update(self):
        self.contador_frames += 1
        if self.contador_frames >= self.frame_rate:
            self.contador_frames = 0
            self.index += 1
            if self.index < len(self.lista_imagens):
                self.image = self.lista_imagens[self.index]
            else:
                self.kill()
import pygame
import sys
from const import *


pygame.init()


tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO_JOGO)
relogio = pygame.time.Clock()

# Fontes para os textos do Menu
fonte_titulo = pygame.font.SysFont("Arial", 50, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 24)

# Estados do Jogo (Controle de telas)
MENU = 0
JOGANDO = 1
estado_atual = MENU


while True:

    relogio.tick(FPS)


    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            # Se estiver no menu e apertar Espaço, inicia o jogo
            if estado_atual == MENU:
                if evento.key == pygame.K_SPACE:
                    estado_atual = JOGANDO

    # 2. Desenho na Tela baseado no Estado Atual
    if estado_atual == MENU:
        tela.fill(PRETO)

        # Renderização dos textos do Menu (Controles e Instruções)
        txt_titulo = fonte_titulo.render(TITULO_JOGO.upper(), True, VERDE)
        txt_subtitulo = fonte_texto.render("CONTROLES DO JOGO", True, VERMELHO)
        txt_setas = fonte_texto.render("Setas Esquerda / Direita: Mover Nave", True, BRANCO)
        txt_espaco = fonte_texto.render("Barra de Espaço: Atirar lasers", True, BRANCO)
        txt_iniciar = fonte_texto.render("Pressione ESPAÇO para Iniciar", True, VERDE)

        # Desenhar/Centralizar os elementos na tela
        tela.blit(txt_titulo, (LARGURA // 2 - txt_titulo.get_width() // 2, 100))
        tela.blit(txt_subtitulo, (LARGURA // 2 - txt_subtitulo.get_width() // 2, 230))
        tela.blit(txt_setas, (LARGURA // 2 - txt_setas.get_width() // 2, 290))
        tela.blit(txt_espaco, (LARGURA // 2 - txt_espaco.get_width() // 2, 340))
        tela.blit(txt_iniciar, (LARGURA // 2 - txt_iniciar.get_width() // 2, 450))

    elif estado_atual == JOGANDO:
        # Por enquanto, preenche a tela de verde para indicar a troca de estado
        tela.fill(VERDE)

    # Atualiza a renderização da janela a cada frame
    pygame.display.flip()
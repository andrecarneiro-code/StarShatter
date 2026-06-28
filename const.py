import pygame

# Configurações da Janela
LARGURA = 800
ALTURA = 600
TITULO_JOGO = "Star Shatter"
FPS = 60

# Cores (RGB)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)

# Configurações de Balanço do Jogo
VELOCIDADE_JOGADOR = 8
VELOCIDADE_MIN_INIMIGO = 3
VELOCIDADE_MAX_INIMIGO = 7
VIDAS_INICIAIS = 3
PONTUACAO_VITORIA = 100

# Caminhos dos Assets
IMG_FUNDO = "assets/image/background.png"
IMG_JOGADOR = "assets/image/player.png"
IMG_INIMIGO = "assets/image/enemy.png"
IMG_TIRO = "assets/image/shot3_1.png"
SND_EXPLOSAO = "assets/sounds/explosion.wav"
SND_FUNDO = "assets/sounds/soundbackground.mp3"
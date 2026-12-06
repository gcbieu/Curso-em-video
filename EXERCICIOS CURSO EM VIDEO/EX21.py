print('----Tocando mp3 com python')

import pygame
pygame.init()
pygame.mixer.music.load('#musica aqui')
pygame.mixer.music.play()
pygame.event.wait()
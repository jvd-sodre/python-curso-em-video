#ex. 21 - faça um programa em python que abra e reproduza o áudio de um arquivo mp3.
import pygame
pygame.mixer.init()
pygame.mixer.music.load('ex21.mp3')
pygame.mixer.music.play()
input('Tocando... aperte Enter para parar')

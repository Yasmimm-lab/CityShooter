#!/usr/bin/python
# -*- coding: utf-8 -*-


import pygame.image
from pygame import Surface, Rect
from pygame.font import Font

from code.Const import WIN_WIDTH, COLOR_PURPLE, MENU_OPTION, COLOR_WHITE, COLOR_YELLOW, WIN_HEIGHT


class Menu:
    def __init__(self, window):
        self.window = window   # <-- faltava isso!
        self.surf = pygame.image.load('./asset/MenuCity.png')
        self.surf = pygame.transform.scale(self.surf, (WIN_WIDTH, WIN_HEIGHT))  # ajusta ao tamanho da janela
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load('./asset/Menu.mp3')
        pygame.mixer_music.play(-1)
        while True:
            # DRAW IMAGED - DESENHO DAS IMAGENS
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(70, "CITY", COLOR_PURPLE, ((WIN_WIDTH / 2), 100))
            self.menu_text(70, "SHOOTER", COLOR_PURPLE, ((WIN_WIDTH / 2), 170))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(28, MENU_OPTION[i], COLOR_YELLOW, ((WIN_WIDTH / 2), 290 + 40 * i))
                else:
                    self.menu_text(28, MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH / 2), 290 + 40 * i))
            pygame.display.flip()

            # Check for all events - cheque por todos os eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # Close window - Fechar janela
                    quit()  # end pygame - Fechar o pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: # DOWN KEY
                         if menu_option < len(MENU_OPTION) - 1:
                             menu_option += 1
                         else:
                             menu_option = 0

                    if event.key == pygame.K_UP: # UP KEY
                         if menu_option < len(MENU_OPTION) - 1:
                             menu_option -= 1
                         else:
                             menu_option = len(MENU_OPTION) - 1

                    if event.key == pygame.K_RETURN:  # ENTER
                        return MENU_OPTION[menu_option]






    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)

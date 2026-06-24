#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.Backgroud import Backgroud
from code.Const import WIN_WIDTH


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'Level1city':
                list_city = []
                for i in range(7):
                    list_city.append(Backgroud(f'Level1city{i}', (0, 0)))
                    list_city.append(Backgroud(f'Level1city{i}', (WIN_WIDTH, 0)))
                return list_city


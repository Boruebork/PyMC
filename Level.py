from pygame import Vector2

import Entity
from Entity import Player, Entity



class Level:
    '''the world-class holding all dimensions blocks and entities'''
    entities : list[Entity] = list()
    player : Player
    def __init__(self):
        self.entities = []
        self.player = Player(Vector2(0, 0))
        self.entities.append(self.player)
        self.entities.append(Entity(Vector2(1, 1)))


import pygame.image
from pygame import Vector2

import Config
from Block import Blocks
from Config import CHUNK_WIDTH, CHUNK_HEIGHT, BLOCK_SIZE
from Entity import Player, Entity

class Chunk:
    blocks: list[list[int]]
    id : int
    def __init__(self, id :int):
        self.blocks = [[1 for j in range(CHUNK_WIDTH)] for i in range(CHUNK_HEIGHT)]
        self.id = id

    def render(self, level):
        for i in range(CHUNK_HEIGHT):
            for j in range(CHUNK_WIDTH):
                x:int = self.id * CHUNK_WIDTH * BLOCK_SIZE + BLOCK_SIZE * j - level.player.pos.x*BLOCK_SIZE
                y:int = BLOCK_SIZE*i + level.player.pos.y*BLOCK_SIZE
                block = Config.block_texture_cache[Config.blocks.getBlockName(self.blocks[i][j])]
                Config.screen.blit(block, (x, y))


class Level:
    """the world-class holding all dimensions blocks and entities"""
    entities : list[Entity] = list()
    chunks : list[Chunk]
    player : Player
    def __init__(self):
        self.chunks = [Chunk(0)]
        self.entities = []
        self.player = Player(Vector2(0, 0))
        self.entities.append(self.player)
        self.entities.append(Entity(Vector2(1, 1)))
    def spawn(self, entity : Entity, pos : Vector2):
        """spawn an entity at given coordinates"""
        entity.pos = pos
        self.entities.append(entity)


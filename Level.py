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
    def getChunkFromPos(self, pos : tuple[int, int]) -> Chunk | None:
        id : int =  pos[1]//BLOCK_SIZE
        for chunk in self.chunks:
            if chunk.id == id:
                return chunk
        return None

    def spawn(self, entity : Entity, pos : Vector2):
        """spawn an entity at given coordinates"""
        entity.pos = pos
        self.entities.append(entity)
    def changeBLockState(self, pos : tuple[int, int], block):
        block_X = pos[0]//BLOCK_SIZE
        block_Y = pos[1]//BLOCK_SIZE
        chunk = self.getChunkFromPos((block_X, block_Y))


def getAbsoluteMousePos(level : Level, mouse_x, mouse_y) -> tuple[int, int]:
    """gets the absolute mouse position in the world, used for click detection block break/place entity interactions"""
    player = level.player

    camera_x = player.x - Config.SCREEN_WIDTH // 2
    camera_y = player.y - Config.SCREEN_HEIGHT // 2

    world_x = mouse_x + camera_x
    world_y = mouse_y + camera_y

    block_x = world_x / BLOCK_SIZE
    block_y = world_y / BLOCK_SIZE
    return block_x, block_y

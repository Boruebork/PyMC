import pygame

BLOCK_SIZE : int = 160
WIDTH :int = 1200
HEIGHT:int = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
CHUNK_WIDTH = 16
CHUNK_HEIGHT = 100
blocks = None
PLAYER_SPEED = 10
block_texture_cache = dict()
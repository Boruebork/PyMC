import pygame


BLOCK_SIZE : int = 160
SCREEN_WIDTH :int = 1200
SCREEN_HEIGHT:int = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
CHUNK_WIDTH = 16
CHUNK_HEIGHT = 100
blocks = None
PLAYER_SPEED = 3
block_texture_cache = dict()
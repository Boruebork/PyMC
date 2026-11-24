import sys

import pygame.display

import Config
from Block import Blocks
from Event import EventHandler, EventBus, GameStartedEvent, GameStoppingEvent, RegistryEvent, EVENT_BUS
import Level
import Renderer
from Config import screen, PLAYER_SPEED
from MCEvents import TickEvent

pygame.init()
icon = pygame.image.load("resources/textures/block/grass_block.png")
pygame.display.set_icon(icon)
pygame.display.set_caption("Minecraft 2D")
level = Level.Level()
Config.blocks = Blocks()
renderer = Renderer.Renderer()
block_texture_cache = dict()
def init() -> None:
    EVENT_BUS.post(RegistryEvent())

    Config.blocks.registerBlocks()
    print("Generating block texture cache...")
    Config.block_texture_cache = Renderer.generate_block_cache()

def render_tick() -> None:
    screen.fill((0, 0, 255))
    renderer.global_chunk_render(level)
    renderer.global_entity_render(level)
def input_tick() -> None:
    keys = pygame.key.get_pressed()
    """keys - for continuous input"""
    if keys[pygame.MOUSEBUTTONDOWN]:
        pass
    if keys[pygame.K_a]:
        level.player.pos.x -= 0.01 * PLAYER_SPEED
    if keys[pygame.K_d]:
        level.player.pos.x += 0.01 * PLAYER_SPEED
    if keys[pygame.K_w]:
        level.player.pos.y += 0.01 * PLAYER_SPEED
    if keys[pygame.K_s]:
        level.player.pos.y -= 0.01 * PLAYER_SPEED
def onGameStart() -> None:
    print("Game Started")
def onGameStop() -> None:
    print("Game Stopping")
EVENT_BUS.add(EventHandler(GameStartedEvent(), onGameStart))
EVENT_BUS.add(EventHandler(GameStoppingEvent(), onGameStop))
init()
EVENT_BUS.post(GameStartedEvent())
while True:
    EVENT_BUS.post(TickEvent.Pre())
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            EVENT_BUS.post(GameStoppingEvent())
            exit()
            #EVENT_BUS.post(GameStoppedEvent())
            sys.exit()
    render_tick()
    pygame.display.flip()
    input_tick()
    EVENT_BUS.post(TickEvent.Post())
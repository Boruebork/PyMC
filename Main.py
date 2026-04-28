import sys

import pygame.display

import Config
from Block import Blocks
from Event import EventHandler, EventBus, GameStartedEvent, GameStoppingEvent, RegistryEvent
import Level
import Renderer
from Config import screen, PLAYER_SPEED

pygame.init()

level = Level.Level()
Config.blocks = Blocks()
renderer = Renderer.Renderer()
event_bus = EventBus()
block_texture_cache = dict()
def init() -> None:
    event_bus.post(RegistryEvent())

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
event_bus.add(EventHandler(GameStartedEvent(), onGameStart))
event_bus.add(EventHandler(GameStoppingEvent(), onGameStop))
init()
event_bus.post(GameStartedEvent())
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            event_bus.post(GameStoppingEvent())
            exit()
            sys.exit()
    render_tick()
    pygame.display.flip()
    input_tick()
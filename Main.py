import sys

import pygame.display

import Event
import Level
import Renderer
from Config import screen

pygame.init()

level = Level.Level()
renderer = Renderer.Renderer()
event_bus = Event.EventBus()
def init() -> None:
    pass
def render_tick() -> None:
    screen.fill((0, 0, 255))
    renderer.global_entity_render(level)
def input_tick() -> None:
    keys = pygame.key.get_pressed()
    """keys - for continuous input"""
    if keys[pygame.K_a]:
        level.player.pos.x -= 0.01
    if keys[pygame.K_d]:
        level.player.pos.x += 0.01
    if keys[pygame.K_w]:
        level.player.pos.y += 0.01
    if keys[pygame.K_s]:
        level.player.pos.y -= 0.01
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
            sys.exit()
    render_tick()
    pygame.display.flip()
    input_tick()
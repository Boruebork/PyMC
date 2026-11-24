import pygame.draw
from pygame import Vector2, SurfaceType

import Block
import Entity
import Level
from Block import Blocks
from Config import screen, BLOCK_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT


def get_chunks_to_render(level : Level.Level) -> list[int]:
    pp : Vector2 = level.player.pos
    arr : list[Level.Chunk]
    id : int = pp.x//16
    return [id -1, id, id + 1]


def generate_block_cache():
    cache : dict[str, Block.Block] = dict()
    for block in Blocks.blocks:
        img = pygame.image.load(f'resources/textures/block/{block.id}.png')
        img = pygame.transform.scale(img, (BLOCK_SIZE, BLOCK_SIZE))
        cache.update({block.id : img})
    return cache


class ChunkRenderer:
    def __init__(self):
        pass

    def render(self, level : Level.Level):
        arr = get_chunks_to_render(level)
        for chunk in level.chunks:
            if chunk.id in arr:
                chunk.render(level)
class EntityRenderer:
    entity : type[Entity.Entity]
    def __init__(self):
        self.entity = Entity.Entity

    def render(self, entity : Entity.Entity, level : Level.Level):
        self.render_hitbox(entity, level)
    def render_hitbox(self, entity : Entity.Entity, level : Level.Level):
        #txt = pygame.font.Font.render("Player", True, (0, 0, 0))
        #screen.blit(txt)
        #print(f'X {entity.hitbox_size[0]}; Y {entity.hitbox_size[1]}')
        pygame.draw.rect(screen, (255, 255, 255), (
            (entity.pos.x - level.player.pos.x) * BLOCK_SIZE + SCREEN_WIDTH // 2 - entity.hitbox_size[0] * BLOCK_SIZE // 2,
            (level.player.pos.y - entity.pos.y) * BLOCK_SIZE + SCREEN_HEIGHT // 2 - entity.hitbox_size[1] // 2 * BLOCK_SIZE,
            entity.hitbox_size[0] * BLOCK_SIZE,
            entity.hitbox_size[1] * BLOCK_SIZE)
                         , 3)
class PlayerRenderer(EntityRenderer):
    def __init__(self):
        super().__init__()
        self.entity = Entity.Player
    def render(self, entity : Entity.Entity, level : Level.Level):
        super().render(entity, level)
class Renderer:
    entity_renderers : list[EntityRenderer] = []
    chunk_renderer : ChunkRenderer
    def __init__(self):
        self.entity_renderers.append(PlayerRenderer())
        self.entity_renderers.append(EntityRenderer())
        self.chunk_renderer = ChunkRenderer()
    def registerEntityRenderer(self, renderer : EntityRenderer):
        self.entity_renderers.append(renderer)
    def global_entity_render(self, level : Level.Level):
        #print('global')
        for renderer in self.entity_renderers:
            for entity in level.entities:
                if isinstance(entity, renderer.entity):
                    renderer.render(entity, level)
                    #print("Rendered", entity.__str__())
    def global_chunk_render(self, level : Level.Level):
        self.chunk_renderer.render(level)




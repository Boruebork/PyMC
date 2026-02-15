import pygame.draw

import Entity
import Level
from Config import screen, BLOCK_SIZE, WIDTH, HEIGHT


class EntityRenderer:
    entity : Entity.Entity
    def __init__(self):
        self.entity = Entity.Entity

    def render(self, entity : Entity.Entity, level : Level.Level):
        self.render_hitbox(entity, level)
    def render_hitbox(self, entity : Entity.Entity, level : Level.Level):
        #txt = pygame.font.Font.render("Player", True, (0, 0, 0))
        #screen.blit(txt)
        #print(f'X {entity.hitbox_size[0]}; Y {entity.hitbox_size[1]}')
        pygame.draw.rect(screen, (255, 255, 255), (
            (entity.pos.x - level.player.pos.x) * BLOCK_SIZE + WIDTH//2 - entity.hitbox_size[0]*BLOCK_SIZE//2,
            (level.player.pos.y - entity.pos.y) * BLOCK_SIZE + HEIGHT//2 - entity.hitbox_size[1]//2*BLOCK_SIZE,
            entity.hitbox_size[0]*BLOCK_SIZE,
            entity.hitbox_size[1]*BLOCK_SIZE)
                         , 3)
class PlayerRenderer(EntityRenderer):
    def __init__(self):
        super().__init__()
        self.entity = Entity.Player
    def render(self, entity : Entity.Entity, level : Level.Level):
        super().render(entity, level)
class Renderer:
    entity_renderers : list[EntityRenderer] = []
    def __init__(self):
        self.entity_renderers.append(PlayerRenderer())
        self.entity_renderers.append(EntityRenderer())
    def global_entity_render(self, level : Level.Level):
        #print('global')
        for renderer in self.entity_renderers:
            for entity in level.entities:
                if isinstance(entity, renderer.entity):
                    renderer.render(entity, level)
                    print("Rendered", entity.__str__())



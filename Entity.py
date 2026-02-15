from pygame import Vector2
class Entity:
    pos : Vector2
    hitbox_size : tuple[int, int] = (1, 1)
    def __init__(self, pos: Vector2):
        self.pos = pos

class Player(Entity):
    def __init__(self, pos: Vector2):
        super().__init__(pos)
        self.hitbox_size = (1, 2)
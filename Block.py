from typing import List

from Event import SubscribeEvent


class Block:
    id : str
    def id(self) -> str:
        return id
    def __init__(self, name:str):
        self.id = name
class Blocks:
    blocks : list['Block'] = []
    def registerBlock(self, id:str):
        self.blocks.append(Block(id))
    @SubscribeEvent
    def registerBlocks(self):
        self.registerBlock("grass_block")
    def getBlockName(self, id:int) -> str:
        if id >= len(self.blocks):
            return "grass_block"
        return self.blocks[id].id


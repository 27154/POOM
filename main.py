import pygame as pg
import sys
from sett import *
from map import *
from player import *
from raycasting import *
from obj_render import *
from sprite_obj import *
from obj_handler import *
from weapons import *



# Defines the initial part of the program.
class game:
    def __init__(self):
        pg.init()
        pg.mouse.set_visible(False)
        self.screen = pg.display.set_mode(RES)
        self.clock = pg.time.Clock()
        self.delta_time = 1
        self.new_game()

    def new_game(self):
        self.map = Map(self)
        self.player = Player(self)
        self.obj_render = ObjectRender(self)
        self.raycasting = Raycasting(self)
        self.object_handler = ObjectHandler(self)
        #self.static_sprite = SpriteObj(self)
        #self.animated_sprite = AnimatedSprite(self)
        self.weapons = Weapon(self)

    def update(self):
        self.player.update()
        self.raycasting.update()
        self.object_handler.update()
        self.weapons.update()
        #self.static_sprite.update()
        #self.animated_sprite.update()
        self.delta_time = self.clock.tick(FPS)
        pg.display.set_caption(f'{self.clock.get_fps() :.1f}')
    def draw(self):
        #self.screen.fill('black')
        self.obj_render.draw()
        self.weapons.draw()
        #self.map.draw()
        #self.player.draw() 

    def check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                pg.quit()
                sys.exit()
    def run(self):
        while True:
            self.check_events()
            self.update()
            self.draw()
            pg.display.flip()

if __name__  == "__main__":
    game = game()
    game.run()


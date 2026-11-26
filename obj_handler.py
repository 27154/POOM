from sprite_obj import*

class ObjectHandler:
    def __init__(self, game):
        self.game = game
        self.sprite_list = []
        self.st_sprite_path = 'sprites'
        self.anm_sprite_path = 'sprites/animated/'
        add_sprite = self.add_sprite

        add_sprite(SpriteObj(game))
        add_sprite(AnimatedSprite(game))
        add_sprite(AnimatedSprite(game, pos=(1.7, 1.7)))
        add_sprite(AnimatedSprite(game, pos=(1.7, 8.5)))
        add_sprite(AnimatedSprite(game, pos=(5.5, 4.75)))
        add_sprite(AnimatedSprite(game, pos=(6.73,4.45)))
        add_sprite(AnimatedSprite(game, path=self.anm_sprite_path + '/red/red0.png', pos=(14.5, 7.4)))
        add_sprite(AnimatedSprite(game, path=self.anm_sprite_path + '/red/red0.png', pos=(12.5, 7.9)))
        add_sprite(AnimatedSprite(game, path=self.anm_sprite_path + '/red/red0.png', pos=(9.5, 7.5)))
    def update(self):
        [sprite.update() for sprite in self.sprite_list]
    def add_sprite(self, sprite):
        self.sprite_list.append(sprite)



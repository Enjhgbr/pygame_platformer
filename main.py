import json


import pygame as pg
import pytmx

pg.init()

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
FPS = 80

TILE_SCALE = 2

font = pg.font.Font(None, 36)


class Retro(pg.sprite.Sprite):
    def __init__(self, map_width, map_height, start_pos, final_pos):
        super(Retro, self).__init__()

        self.load_animations()
        self.current_animation = self.animation
        self.image = self.current_animation[0]
        self.current_image = 0

        self.rect = self.image.get_rect()
        self.rect.bottomleft = start_pos
        self.left_edge = start_pos[0]
        self.right_edge = final_pos[0] + self.image.get_width()

        # Начальная скорость и гравитация
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 2
        self.is_jumping = False
        self.map_width = map_width * TILE_SCALE
        self.map_height = map_height * TILE_SCALE

        self.timer = pg.time.get_ticks()
        self.interval = 200

        self.direction = "right"

    def load_animations(self):
        tile_scale = 3
        tile_size = 32

        self.animation = []


        num_images_retro = 2
        spritesheet_retro = pg.image.load("sprites/Sprite Pack 5/Sprite Pack 5/1 - Robo Retro/Flying_(32 x 32).png")
        #self.animation.append(spritesheet_retro)
        #self.animation.append(pg.transform.flip(spritesheet_retro, True, False))

        for i in range(num_images_retro):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet_retro.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.animation.append(image)

        self.walk_animation_left = [pg.transform.flip(image, True, False) for image in self.animation]



    def update(self, platforms):
        if self.direction == "right":
            self.velocity_x = 1
            if self.rect.right >= self.right_edge:
                self.direction = "left"
                self.current_animation = self.walk_animation_left
        elif self.direction == "left":
            self.velocity_x = -1
            if self.rect.left <= self.left_edge:
                self.direction = "right"
                self.current_animation = self.animation

        new_x = self.rect.x + self.velocity_x
        if 0 <= new_x <= self.map_width - self.rect.width:
            self.rect.x = new_x

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        for platform in platforms:
            if platform.rect.collidepoint(self.rect.midbottom):
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
                self.is_jumping = False

            elif platform.rect.collidepoint(self.rect.midtop):
                self.rect.top = platform.rect.bottom
                self.velocity_y = 0

            elif platform.rect.collidepoint(self.rect.midleft):
                self.rect.bottom = platform.rect.right
            elif platform.rect.collidepoint(self.rect.midright):
                self.rect.top = platform.rect.left

        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.current_animation):
                self.current_image = 0
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()


class Fire(pg.sprite.Sprite):
    def __init__(self, map_width, map_height):
        super(Fire, self).__init__()

        self.load_animations()
        self.current_animation = self.animation
        self.image = self.current_animation[0]
        self.current_image = 0

        self.rect = self.image.get_rect()
        self.rect.center = (200, 100)  # Начальное положение персонажа
        self.left_edge = 250
        self.right_edge = 400

        # Начальная скорость и гравитация
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 2
        self.is_jumping = False
        self.map_width = map_width * TILE_SCALE
        self.map_height = map_height * TILE_SCALE
        self.hp = 5
        self.timer = pg.time.get_ticks()
        self.interval = 200
        self.damage_timer = pg.time.get_ticks()
        self.damage_interval = 1000

        self.timer = pg.time.get_ticks()
        self.interval = 300

        self.direction = "right"

    def get_damage(self):
        if pg.time.get_ticks() - self.damage_timer > self.damage_interval:
            self.hp -= 1
            self.damage_timer = pg.time.get_ticks()
            print("minus hit points from fire")
            print(self.hp)

    def load_animations(self):
        tile_scale = 3
        tile_size = 32

        self.animation = []

        num_images_fire = 5
        spritesheet_fire = pg.image.load(
            "sprites/Sprite Pack 5/Sprite Pack 5/9 - Wispy Fire/Weak_Flicker_(32 x 32).png")


        for i in range(num_images_fire):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet_fire.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.animation.append(image)

    def update(self, platforms):
        if self.direction == "right":
            self.velocity_x = 1
            if self.rect.right >= self.right_edge:
                self.direction = "left"
        elif self.direction == "left":
            self.velocity_x = -1
            if self.rect.left <= self.left_edge:
                self.direction = "right"

        new_x = self.rect.x + self.velocity_x
        if 0 <= new_x <= self.map_width - self.rect.width:
            self.rect.x = new_x

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        for platform in platforms:
            if platform.rect.collidepoint(self.rect.midbottom):
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
                self.is_jumping = False

            elif platform.rect.collidepoint(self.rect.midtop):
                self.rect.top = platform.rect.bottom
                self.velocity_y = 0

            elif platform.rect.collidepoint(self.rect.midleft):
                self.rect.bottom = platform.rect.right
            elif platform.rect.collidepoint(self.rect.midright):
                self.rect.top = platform.rect.left

        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.current_animation):
                self.current_image = 0
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()


class Player(pg.sprite.Sprite):
    def __init__(self, map_width, map_height):
        super(Player, self).__init__()

        self.load_animations()
        self.current_animation = self.idle_animation_right
        self.image = self.current_animation[0]
        self.current_image = 0

        self.rect = self.image.get_rect()
        self.rect.center = (200, 100)  # Начальное положение персонажа

        # Начальная скорость и гравитация
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 2
        self.is_jumping = False
        self.map_width = map_width * TILE_SCALE
        self.map_height = map_height * TILE_SCALE

        self.timer = pg.time.get_ticks()
        self.interval = 200

        self.hp = 10
        self.damage_timer = pg.time.get_ticks()
        self.damage_interval = 1000



    def get_damage(self):
        if pg.time.get_ticks() - self.damage_timer > self.damage_interval:
            self.hp -= 1
            self.damage_timer = pg.time.get_ticks()
            print("minus hit points from player")
            print(self.hp)

    def load_animations(self):
        tile_size = 32
        tile_scale = 3

        self.idle_animation_right = []
        self.walk_animation_right = []

        num_images = 4
        spritesheet = pg.image.load("sprites/Sprite Pack 3/Sprite Pack 3/1 - Gum Bot/Idle (32 x 32).png")

        num_images_walking = 6
        spritesheet_walking = pg.image.load("sprites/Sprite Pack 3/Sprite Pack 3/1 - Gum Bot/Walking (32 x 32).png")

        for i in range(num_images):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.idle_animation_right.append(image)

        self.idle_animation_left = [pg.transform.flip(image, True, False) for image in self.idle_animation_right]

        for i in range(num_images_walking):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet_walking.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.walk_animation_right.append(image)

        self.walk_animation_left = [pg.transform.flip(image, True, False) for image in self.walk_animation_right]

    def update(self, platforms):
        keys = pg.key.get_pressed()
        if keys[pg.K_SPACE] and not self.is_jumping:
            self.jump()

        if keys[pg.K_a]:
            if self.current_animation != self.walk_animation_left:
                self.current_animation = self.walk_animation_left
                self.current_image = 0
            self.velocity_x = -10
        elif keys[pg.K_d]:
            if self.current_animation != self.walk_animation_right:
                self.current_animation = self.walk_animation_right
                self.current_image = 0
            self.velocity_x = 10
        else:
            if self.current_animation == self.walk_animation_right:
                self.current_animation = self.idle_animation_right
                self.current_image = 0
            elif self.current_animation == self.walk_animation_left:
                self.current_animation = self.idle_animation_left
                self.current_image = 0
            self.velocity_x = 0

        self.rect.x += self.velocity_x
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_x > 0:
                    self.rect.right = platform.rect.left
                elif self.velocity_x < 0:
                    self.rect.left = platform.rect.right

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.is_jumping = False
                elif self.velocity_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0

        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image = (self.current_image + 1) % len(self.current_animation)
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()

    def jump(self):
        self.velocity_y = -25
        self.is_jumping = True


class Platformer(pg.sprite.Sprite):
    def __init__(self, image, x, y, width, height):
        super(Platformer, self).__init__()
        self.image = pg.transform.scale(image, (width * TILE_SCALE, height * TILE_SCALE))
        self.rect = self.image.get_rect()
        self.rect.x = x * TILE_SCALE
        self.rect.y = y * TILE_SCALE

class Ball(pg.sprite.Sprite):
    def __init__(self, player_rect, direction):
        super(Ball, self).__init__()

        self.direction = direction
        self.speed = 10

        self.image = pg.image.load("sprites/шар.png")
        self.image = pg.transform.scale(self.image, (30, 30))

        self.rect = self.image.get_rect()

        if self.direction == "right":
            self.rect.x = player_rect.right
        else:
            self.rect.x = player_rect.left
        self.rect.y = player_rect.centery

    def update(self):
        if self.direction == "right":
            self.rect.x += self.speed
        else:
            self.rect.x -= self.speed

class Crystal(pg.sprite.Sprite):
    # def __init__(self):
    #     super(Crystal, self).__init__()
    #     self.spritesheet = pg.image.load("sprites/Coin_Gems/spr_coin_strip4.png")
    #     self.num_images_crystal = 4
    #     self.tile_size = 16
    #     self.tile_scale = 2
    #     self.idle_animation = []

    def __init__(self, x, y):
        super(Crystal, self).__init__()

        self.load_animations()

        self.image = self.images[0]
        self.current_image = 0

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


        self.timer = pg.time.get_ticks()
        self.interval = 200

    def load_animations(self):
        tile_scale = 3
        tile_size = 16

        self.images = []

        num_images_retro = 4
        spritesheet_crystal = pg.image.load("sprites/Coin_Gems/spr_coin_strip4.png")
        for i in range(num_images_retro):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet_crystal.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.images.append(image)

    def update(self):
        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.images):
                self.current_image = 0
            self.image = self.images[self.current_image]
            self.timer = pg.time.get_ticks()

class Portal(pg.sprite.Sprite):
    def __init__(self, x, y):
        super(Portal, self).__init__()

        self.load_animations()

        self.image = self.images[0]
        self.current_image = 0
        self.mask = pg.mask.from_surface(self.image)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = y


        self.timer = pg.time.get_ticks()
        self.interval = 200

    def load_animations(self):
        tile_scale = 4
        tile_size = 64

        self.images = []

        num_images_portal = 8
        spritesheet_crystal = pg.image.load("sprites/portal.png").convert_alpha()

        for i in range(num_images_portal):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet_crystal.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            image = pg.transform.flip(image, False, True)
            self.images.append(image)
            print(len(self.images))

    def update(self):
        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            print(self.current_image)
            if self.current_image >= len(self.images):
                self.current_image = 0
            self.image = self.images[self.current_image]
            self.timer = pg.time.get_ticks()


class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Платформер")
        self.level = 1
        self.setup()




    # noinspection PyAttributeOutsideInit

    def setup(self):
        self.mode = "game"

        self.clock = pg.time.Clock()
        self.is_running = False
        self.camera_x = 0
        self.camera_y = 0
        self.camera_speed = 4
        self.all_sprites = pg.sprite.Group()
        self.platforms = pg.sprite.Group()
        self.enemies = pg.sprite.Group()
        self.balls = pg.sprite.Group()
        self.crystals = pg.sprite.Group()
        self.portal = pg.sprite.Group()
        self.tmx_map = pytmx.load_pygame(f"maps/tileset/level{self.level}.tmx")
        self.map_pixel_width = self.tmx_map.width * self.tmx_map.tilewidth * TILE_SCALE
        self.map_pixel_height = self.tmx_map.height * self.tmx_map.tileheight * TILE_SCALE
        self.collected_crystals = 0

        for layer in self.tmx_map:

            if layer.name == "main":
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)

                    if tile:
                        platform = Platformer(tile, x * self.tmx_map.tilewidth, y * self.tmx_map.tileheight,
                                              self.tmx_map.tilewidth,
                                              self.tmx_map.tileheight)
                        self.all_sprites.add(platform)
                        self.platforms.add(platform)

            elif layer.name == "decor":
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)

                    if tile:
                        platform = Platformer(tile, x * self.tmx_map.tilewidth, y * self.tmx_map.tileheight,
                                              self.tmx_map.tilewidth,
                                              self.tmx_map.tileheight)
                        self.all_sprites.add(platform)
                self.coins_amount = len(self.crystals.sprites())


            elif layer.name == "crystals":
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)

                    if tile:
                        crystals = Crystal(x * self.tmx_map.tilewidth * TILE_SCALE, y * self.tmx_map.tileheight * TILE_SCALE)
                        self.all_sprites.add(crystals)
                        self.crystals.add(crystals)

                self.crystals_amount = len(self.crystals.sprites())

            elif layer.name == "portal":
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)

                    if tile:
                        portal = Portal(x * self.tmx_map.tilewidth * TILE_SCALE, y * self.tmx_map.tileheight * TILE_SCALE)
                        self.all_sprites.add(portal)
                        self.portal.add(portal)






        with open(f"maps/tileset/level{self.level}_enemies.json", "r") as json_file:
            data = json.load(json_file)

        for enemy in data["enemies"]:
            if enemy["name"] == "Retro":

                x1 = enemy["start_pos"][0] * TILE_SCALE * self.tmx_map.tilewidth
                y1 = enemy["start_pos"][0] * TILE_SCALE * self.tmx_map.tilewidth

                x2 = enemy["final_pos"][0] * TILE_SCALE * self.tmx_map.tileheight
                y2 = enemy["final_pos"][0] * TILE_SCALE * self.tmx_map.tileheight

                self.retro = Retro(self.map_pixel_width, self.map_pixel_height, [x1, y1], [x2, y2])
                self.enemies.add(self.retro)
                self.all_sprites.add(self.retro)

        self.player = Player(self.map_pixel_width, self.map_pixel_height)
        self.all_sprites.add(self.player)

        self.fire = Fire(self.map_pixel_width, self.map_pixel_height)
        self.all_sprites.add(self.fire)

        self.enemies.add(self.fire)



        print(self.is_running)
        self.run()

    def run(self):
        self.is_running = True
        while self.is_running:
            self.event()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        print(self.is_running)
        pg.quit()
        quit()

    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False

            if self.mode == "game over":
                if event.type == pg.KEYDOWN:
                    self.setup()

            if self.level >= 4:
                win_text = font.render("YOU WIN", True, (0, 255, 0))
                win_text_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                self.screen.blit(win_text, win_text_rect)
                if event.type == pg.KEYDOWN:
                    quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RETURN:  # нажатие на Enter (в pygame это pg.K_RETURN)
                    if self.player.current_animation in (self.player.idle_animation_right, self.player.walk_animation_right):
                        direction = "right"
                    else:
                        direction = "left"
                    ball = Ball(self.player.rect, direction)
                    self.balls.add(ball)
                    self.all_sprites.add(ball)

        keys = pg.key.get_pressed()

        # if keys[pg.K_LEFT]:
        #     self.camera_x += self.camera_speed
        # if keys[pg.K_RIGHT]:
        #     self.camera_x -= self.camera_speed
        # if keys[pg.K_UP]:
        #     self.camera_y += self.camera_speed
        # if keys[pg.K_DOWN]:
        #     self.camera_y -= self.camera_speed

    def update(self):
        if self.player.hp <= 0:
            self.mode = "game over"
            return
        for enemy in self.enemies.sprites():
            if pg.sprite.collide_mask(self.player, enemy):
                self.player.get_damage()

        self.player.update(self.platforms)
        for enemy in self.enemies.sprites():
            enemy.update(self.platforms)

        self.balls.update()
        pg.sprite.groupcollide(self.balls, self.enemies, True, True)
        pg.sprite.groupcollide(self.balls, self.platforms, True, False)

        self.crystals.update()

        self.portal.update()

        hits = pg.sprite.spritecollide(self.player, self.crystals, True, pg.sprite.collide_mask)
        for hit in hits:
            pg.sprite.spritecollide(self.player, self.portal, False, pg.sprite.collide_mask)
            self.collected_crystals += 1




        hits_portal = pg.sprite.spritecollide(self.player, self.portal, False, pg.sprite.collide_mask)
        for hit in hits_portal:
            if self.collected_crystals > self.crystals_amount / 2 and self.level < 3:
                self.level += 1
                self.setup()






        self.camera_x = self.player.rect.x - SCREEN_WIDTH // 2
        self.camera_y = self.player.rect.y - SCREEN_HEIGHT // 2

        self.camera_x = max(0, min(self.camera_x, self.map_pixel_width - SCREEN_WIDTH))
        self.camera_y = max(0, min(self.camera_y, self.map_pixel_height - SCREEN_HEIGHT))



    def draw(self):
        self.screen.fill("light blue")

        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, sprite.rect.move(-self.camera_x, -self.camera_y))

        pg.draw.rect(self.screen, pg.Color("red"), (SCREEN_WIDTH // 28, SCREEN_HEIGHT // 13, self.player.hp * 20, 40))
        pg.draw.rect(self.screen, pg.Color("black"), (SCREEN_WIDTH // 28, SCREEN_HEIGHT // 13, 200, 40), 3)
        crystals_text = font.render(f"crystals count: {self.collected_crystals}", True, (0, 0, 0))
        crystals_text_rect = crystals_text.get_rect(center = (SCREEN_WIDTH // 9, SCREEN_HEIGHT // 4.5))
        self.screen.blit(crystals_text, crystals_text_rect)

        if self.mode == "game over":
            text = font.render("YOU LOST", True, (255, 0, 0))
            text_rect = text.get_rect(center = (SCREEN_WIDTH //2, SCREEN_HEIGHT // 2))
            self.screen.blit(text, text_rect)

        if self.collected_crystals > self.crystals_amount / 2 and self.level == 3:
            win_text = font.render("YOU WIN", True, (0, 255, 0))
            win_text_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(win_text, win_text_rect)


        # elif self.level == 4:
        #     win_text = font.render("YOU WIN", True, (0, 255, 0))
        #     win_text_rect = win_text.get_rect(center = (SCREEN_WIDTH //2, SCREEN_HEIGHT // 2))
        #     self.screen.blit(win_text, win_text_rect)
        #     quit()

        # self.all_sprites.draw(self.screen)

        pg.display.flip()


if __name__ == "__main__":
    game = Game()

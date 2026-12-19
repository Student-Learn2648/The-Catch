from pygame import *
screen = display.set_mode((700, 500))
display.set_caption("The Catch")
win_width = 700
win_height = 500
background = transform.scale(image.load("background.jpg"), (700, 500))
mixer.init()
kick = mixer.Sound('kick.ogg')
money = mixer.Sound('money.ogg')
mixer.music.load('jungles.ogg')
mixer.music.play()
font.init()
font = font.Font(None, 70)
lose = font.render('YOU LOSE!', True, (180, 0 ,0))
win = font.render('YOU WIN!', True, (0, 255, 0))
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        old_x = self.rect.x
        old_y = self.rect.y
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        elif keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        elif keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        elif keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
        if (sprite.collide_rect(self, w1) or sprite.collide_rect(self, w2) or sprite.collide_rect(self, w3) or sprite.collide_rect(self, w4) or sprite.collide_rect(self, w5)):
            self.rect.x = old_x
            self.rect.y = old_y
    def shoot(self):
        bullet = Bullet('bullet.jpeg', self.rect.right, self.rect.centery, 15, 20, 15)
        bullets.add(bullet)
player = Player('hero.png', 5, win_height - 80, 4)
class Enemy(GameSprite):
    direction = "left"
    def update(self):
        if self.rect.x <= 470:
            self.direction = "right"
        if self.rect.x >= win_width - 85:
            self.direction = "left"
        if self.direction == "left":
            self.rect.x -= self.speed
        if self.direction == "right":
            self.rect.x += self.speed
enemy1 = Enemy('cyborg.png', win_width - 80, 300, 2)
enemy2 = Enemy('cyborg.png', win_width - 140, 230, 2)
class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed)
        self.image = transform.scale(self.image, (size_x, size_y))
        self.speed = player_speed
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width+10:
            self.kill()
class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.wall_x = wall_x
        self.wall_y = wall_y
        self.wall_width = wall_width
        self.wall_height = wall_height
        self.image = Surface((self.wall_width, self.wall_height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def reset(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))
w1 = Wall(154, 205, 50, 100, 20, 500, 20)
w2 = Wall(154, 205, 50, 100, 140, 20, 350)
w3 = Wall(154, 205, 50, 250, 20, 20, 350)
w4 = Wall(154, 205, 50, 400, 140, 20, 350)
w5 = Wall(154, 205, 50, 400, 140, 150, 20)
final = GameSprite('Treasure.png', win_width - 120, win_height - 80, 0)
bullets = sprite.Group()
game = True
finish = False
clock = time.Clock()
FPS = 60
monsters = sprite.Group()
monsters.add(enemy1)
monsters.add(enemy2)
while game == True:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                player.shoot()
    if finish != True:
        screen.blit(background,(0, 0))
        bullets.update()
        player.update()
        monsters.update()
        monsters.draw(screen)
        player.reset()
        bullets.draw(screen)
        w1.reset()
        w2.reset()
        w3.reset()
        w4.reset()
        w5.reset()
        final.reset()
        sprite.groupcollide(monsters, bullets, True, True)
        if sprite.spritecollide(player, monsters, False):
            finish = True
            screen.blit(lose, (200, 200))
            kick.play()
        elif sprite.collide_rect(player, final):
            finish = True
            screen.blit(win, (200, 200))
            money.play() 
    display.update()
    clock.tick(FPS)
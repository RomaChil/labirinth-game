from pygame import *


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed
    
    def reset(self):
        win.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 70:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 70:
            self.rect.y += self.speed
    def fire(self):
        bullet = Bullet("images/bullet.png", self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

      
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

bullets = sprite.Group()



class Enemy(GameSprite):
    def update(self, target):

        if self.rect.x < target.rect.x:
            self.rect.x += self.speed
        elif self.rect.x > target.rect.x:
            self.rect.x -= self.speed

        if self.rect.y < target.rect.y:
            self.rect.y += self.speed
        elif self.rect.y > target.rect.y:
            self.rect.y -= self.speed


class Wall(sprite.Sprite):
    def __init__(self, color, x, y, width, height):
        super().__init__()
        self.image = Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw_wall(self):
        win.blit(self.image, (self.rect.x, self.rect.y))


win_width, win_height = 700, 500
win = display.set_mode((win_width, win_height))
display.set_caption("Space Adventure")
background = transform.scale(image.load("images/background.jpg"), (win_width, win_height))


player = Player("images/hero.png", 5, win_height - 80, 60, 60, 5)
monster = Enemy("images/cyborg.png", win_width - 100, 250, 65, 65, 1) 
final = GameSprite("images/treasure.png", win_width - 100, win_height - 100, 70, 70, 0)


WALL_COLOR = (0, 255, 255) 
walls = [
    Wall(WALL_COLOR, 100, 20, 500, 10),
    Wall(WALL_COLOR, 100, 20, 10, 350),
    
    Wall(WALL_COLOR, 350, 130, 10, 250),
    Wall(WALL_COLOR, 480, 130, 10, 370),
    Wall(WALL_COLOR, 230, 130, 250, 10)
]


font.init()
f = font.Font(None, 70)
win_text = f.render('ПОБЕДА!', True, (0, 255, 0))
lose_text = f.render('ПРОИГРАЛИ!', True, (255, 0, 0))


game = True
finish = False
clock = time.Clock()
FPS = 60

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        
        if e.type == KEYDOWN:
            if e.key == K_r:
                finish = False
                player.rect.x = 5
                player.rect.y = win_height - 80
                monster.rect.x = win_width - 100
                monster.rect.y = 250

    if not finish:
        win.blit(background, (0, 0))
        
        player.update()
        monster.update(player)
        

       
        for w in walls:
            if sprite.collide_rect(monster, w):
                
                if monster.rect.x < player.rect.x: monster.rect.x -= monster.speed
                else: monster.rect.x += monster.speed

        player.reset()
        monster.reset()
        final.reset()
        
        for w in walls:
            w.draw_wall()

     
        if sprite.collide_rect(player, monster):
            finish = True
            win.blit(lose_text, (150, 200))
        
    
        for w in walls:
            if sprite.collide_rect(player, w):
                finish = True
                win.blit(lose_text, (150, 200))

   
        if sprite.collide_rect(player, final):
            finish = True
            win.blit(win_text, (150, 200))

    display.update()
    clock.tick(FPS)
import pygame

import random

from Cannonball import CannonB

from Player import Player

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('CANNON_sound_effect.mp3')
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1082
LEFT = 1
BACKGROUND_IMAGE = 'cave.jpg'
REFRESH_RATE = 60
WIDTH = 50
HEIGHT = 500
time_count = 0
Pxv =0
Pyv = 0
A = False
W = False
D = False
vx = 0
vy = 0
GameOver = False
wall1 = True
wall2 = True
celling = True
floor = False

size = (WINDOW_WIDTH, WINDOW_HEIGHT)
screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()
img = pygame.image.load(BACKGROUND_IMAGE)
pygame.display.set_caption("Game")
Cannon_Image = pygame.image.load('Cannon.webp')
player = Player(50,600)

player1 = pygame.sprite.Group()
player1.add(player)
balls_list = pygame.sprite.Group()
new_balls_list = pygame.sprite.Group()
Cannon_Image.set_colorkey((255, 255, 255))
finish = False
while not finish:
 for event in pygame.event.get():
  if event.type == pygame.QUIT:
    finish = True
  elif event.type == pygame.KEYDOWN:
   if event.key == pygame.K_a:
     A = True
   elif event.key == pygame.K_d:
     D = True
   if event.key == pygame.K_w:
     W = True

 if time_count%120 == 0:
    ball = CannonB(975, 530)
    vx1 = random.randint(-9, -3)
    vy1 = random.randint(-4, 0)
    ball.update_v(vx1, vy1)
    balls_list.add(ball)
    pygame.mixer.music.play()
 if W and celling:
     Pyv = -6
 else: 
     Pyv = vy
 if A and wall1:
     Pxv = -4
 elif D and wall2:
     Pxv = 4
 else:
     Pxv = vx
 player.update_v(Pxv, Pyv)
 for ball in balls_list:
    ball.update_loc()
 player.update_loc()
 x, y = player.get_pos()
 if x < 0:
   vx = -x
   wall1 = False
 elif x > WINDOW_WIDTH:
   vx = WINDOW_WIDTH - x
   wall2 = False
 else: 
   vx = Pxv
   wall1 = True
   wall2 = True
 if y > 600:
    vy = 600-y
    celling =True
    floor = True
 elif y < 200:
    vy = 3
    celling = False
 else: 
   vy = Pyv
 player.update_v(vx, vy)
 if floor:
   vy=0
   floor = False
 # find which balls collide and should be removed
 new_balls_list.empty()
 for ball in balls_list:
    balls_hit_list = pygame.sprite.spritecollide \
    (ball, balls_list, False)
    if len(balls_hit_list) == 1: # ball collides
      # only with itself
      new_balls_list.add(ball)
    if pygame.sprite.spritecollide \
      (player, balls_list, False):
      GameOver = True
 balls_list.empty()
 for ball in new_balls_list:
    balls_list.add(ball)
 # update screen with surviving balls
 screen.blit(img, (0, 0))
 screen.blit(Cannon_Image, (1000, 500))
 balls_list.draw(screen)
 player1.draw(screen)
 A = False
 W = False
 D = False
 pygame.display.flip()
 clock.tick(REFRESH_RATE)
 time_count+=1
 if GameOver:
   print("YOU LOSE, game over")
   finish = True
 elif time_count == 1200:
   print("YOU WON, game over")
   finish = True

pygame.quit()
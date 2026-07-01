import pygame

pygame.init()
MOVING_IMAGE = 'Player.jpeg'
HORIZONTAL_VELOCITY = 3
VERTICAL_VELOCITY = 5
class Player(pygame.sprite.Sprite):
 def __init__(self, x, y):
  super(Player , self).__init__()
  self.image = pygame.image.load(MOVING_IMAGE).convert()
  self.image.set_colorkey((255,255,255))
  self.rect = self.image.get_rect()
  self.rect.x = x
  self.rect.y = y
  self.__vx = HORIZONTAL_VELOCITY
  self.__vy = VERTICAL_VELOCITY
 def update_v(self, vx, vy):
  self.__vx = vx
  self.__vy = vy
 def update_loc(self):
  self.rect.x += self.__vx
  self.rect.y += self.__vy
 def get_pos(self):
  return self.rect.x, self.rect.y
 def get_v(self):
  return self.__vx, self.__vy
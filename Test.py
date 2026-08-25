import numpy as np
import pygame
from dataclasses import dataclass

# --- НАСТРОЙКИ ОКНА ---
# Рекомендую начать с небольшого разрешения (например, 320x240 или 400x300).
# Для пиксельного движка «с нуля» на чистом процессоре это даст огромную скорость.
WIDTH, HEIGHT = 400, 300

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Custom Engine Base")
clock = pygame.time.Clock()

pixel_buffer = np.zeros((WIDTH, HEIGHT, 3), dtype=np.uint8)

# --- ПЕРЕМЕННЫЕ ДВИЖКА ---
# Начальные координаты нашей движущейся точки
dot_x, dot_y = 0.0, 150.0
speed = 120.0  # Скорость движения в пикселях за секунду


@dataclass
class Point:
  x: int = 0
  y: int = 0

  


def line (a, b, color=(255, 255, 255)):
  dx = abs(b.x-a.x)
  dy = abs(b.y-a.y)
  r = 0
  kx = 0
  ky = 0

  if dx<dy:
    #y длинее, идем по нему
    if b.y<a.y:
      p = [b, a]
    else:
      p = [a, b]
    kx = (p[1].x-p[0].x)/(p[1].y-p[0].y) if dy!=0 else 0
    r = range(p[0].y, p[1].y + 1)

    for i in r:
      x = int(p[0].x+kx*(i-p[0].y))
      if 0 <= x < WIDTH and 0 <= i < HEIGHT:
        pixel_buffer[x, i] = color
  else:
    if b.x<a.x:
      p = [b, a]
    else:
      p = [a, b]
    ky = (p[1].y-p[0].y)/(p[1].x-p[0].x) if dx!=0 else 0
    r = range(p[0].x, p[1].x + 1)

    for i in r:
      y = int(p[0].y+ky*(i-p[0].x))
      if 0 <= i < WIDTH and 0 <= y < HEIGHT:
        pixel_buffer[i, y] = color



def triangle (a, b, c, color=(255, 255, 255)):
  line (a, b, color)
  line (a, c, color)
  line (b, c, color)





running = True
while running:
  # 1. СЧИТЫВАНИЕ ТАЙМИНГОВ (Delta Time)
  # dt — это время в секундах, прошедшее с прошлого кадра (примерно 0.016 сек для 60 FPS).
  # Оно нужно, чтобы всё двигалось плавно и с одинаковой скоростью на любом компьютере.
  dt = clock.tick(60) / 1000.0

  # 2. ОБРАБОТКА СОБЫТИЙ И ВВОДА
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  # Пример управления: удерживаем стрелки для изменения высоты
  keys = pygame.key.get_pressed()
  if keys[pygame.K_UP]:
    dot_y -= 150 * dt
  if keys[pygame.K_DOWN]:
    dot_y += 150 * dt

  # 3. ЛОГИКА / ФИЗИКА ДВИЖКА
  dot_x += speed * dt  # Движение зависит от времени, а не от FPS
  if dot_x >= WIDTH:
    dot_x = 0

  # Ограничиваем координаты, чтобы не вылететь за границы массива
  x_idx = int(dot_x) % WIDTH
  y_idx = max(0, min(int(dot_y), HEIGHT - 1))

  # 4. РЕНДЕРИНГ (РАБОТА С МАССИВОМ ПИКСЕЛЕЙ)
  # Создаем пустой черный буфер кадра размера (WIDTH, HEIGHT, 3 цвета RGB)
  # dtype=np.uint8 означает, что каждый цвет — это число от 0 до 255 (1 байт)
  pixel_buffer = np.zeros((WIDTH, HEIGHT, 3), dtype=np.uint8)

  # --- ЗДЕСЬ ПИШЕТСЯ ВАШ ДВИЖОК ---
  # Красим один пиксель. Обратите внимание: NumPy принимает координаты как [X, Y]
  # Задаем цвет в формате RGB: (255, 255, 255) — белый
  pixel_buffer[x_idx, y_idx] = (255, 255, 255)

  # Пример: красим еще один пиксель (красный) чуть ниже
  if y_idx + 10 < HEIGHT:
    pixel_buffer[x_idx, y_idx + 10] = (255, 0, 0)
  # ---------------------------------



  a = Point(20, 30)
  b = Point(20, 10)
  line(a, b)

  ta = Point(50, 40)
  tb = Point(70, 100)
  tc = Point(90, 70)
  triangle(ta, tb, tc)





  # 5. ВЫВОД НА ЭКРАН
  # Копируем весь готовый массив пикселей напрямую в память видеопамяти Pygame
  pygame.surfarray.blit_array(screen, pixel_buffer)
  pygame.display.flip()

pygame.quit()
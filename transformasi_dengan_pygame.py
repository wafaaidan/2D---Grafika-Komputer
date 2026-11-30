import pygame
import numpy as np

# Fungsi Matrix Translasi
def translation(tx, ty):
  return np.array([
      [1, 0, tx],
      [0, 1, ty],
      [0, 0, 1]
  ], dtype = float)
# Fungsi Matrix Scaling
def scaling(sx, sy):
  return np.array([
      [sx, 0, 0],
      [0, sy, 0],
      [0, 0, 1]
  ], dtype = float)

#skrip untuk Midpoint circle
def midpoint_crl(surface, color, position, radius, filled = True):
  xc, yc = int(position[0]), int(position[1])
  x = 0
  y = radius
  p = 1 - radius
  while x <= y:
    if filled:
      # bagian dalam circle
      spans = [
          (yc + y, xc - x, xc + x),
          (yc - y, xc - x, xc + x),
          (yc + x, xc - y, xc + y),
          (yc - x, xc - y, xc + y)
      ]
      for py, x1, x2 in spans:
        if 0 <= py < height:
          for px in range(x1, x2 + 1):
            if 0 <=px < width:
              surface.set_at((px, py), color)
    else:
    #Draw garis tepi linckaran
      points = [
          (xc + x, yc + y),
          (xc - x, yc + y),
          (xc + x, yc - y),
          (xc - x, yc - y),
          (xc + y, yc + x),
          (xc - y, yc + x),
          (xc + y, yc - x),
          (xc - y, yc - x)
      ]
      for px, py in points:
        if 0 <= px < width and 0 <= py < height:
          surface.set_at((px, py), color)
    # Perhitungan midpoint
    x += 1
    if p < 0:
      p += 2 * x + 1
    else:
      y -= 1
      p += 2 * (x - y) + 1


# Skrip untuk pygame
pygame.init()
#membuat display window
width = 800
height = 500
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock() # tambah clock time

#coloring bg
BACKGROUND = (255, 255, 255)
RED = (200, 40, 40)

# posisi dan ukuran bola
position = np.array([400.0, 100.0])#posisi default
radius = 10 #jari jari default
velocity_y = 0.0 #kecepatan awal
gravity = 0.5 #setting percepatan gravitasi
bounce_factor = 0.85
ground_y = 430 #posisi tanah
speed_factor = 1.0


# program running game
running = True
paused = False
resting = False
while running:
  clock.tick(60)
  for event in pygame.event.get():
    if event.type == pygame.QUIT: #User dapat exit dari game dan running stop
      running = False
    if event.type == pygame.KEYDOWN: # kontrol keyboaard w, a, s, d, + dan -
      if event.key == pygame.K_SPACE: 
        paused = not paused #animasi play
      if event.key == pygame.K_r:
        position = np.array([400.0, 100.0])
        velocity_y = 0.0
        resting = False
      if event.key == pygame.K_LSHIFT:
        speed_factor = min(speed_factor + 0.2, 3.0)
      if event.key == pygame.K_RSHIFT:
        speed_factor = max(speed_factor - 0.2, 0.2)
    
    # Proses animasi
    if not paused and not resting:
      #hitung velocity kecepatan akibat gravitasi
      velocity_y += gravity * speed_factor

      #matriks translasi
      T = translation(0, velocity_y * speed_factor)

      #posisi koordinat homogen
      P = np.array([
        position[0],
        position[1],
        1
      ])

      # count posisi baru
      new_position = T @ P
      position = new_position[:2]
  screen.fill(BACKGROUND)
 
  # scaling berdasarkan posisi
  #membatasi rasio posisi antara 0 - 1
  ratio = np.clip(
    position[1] / (ground_y - radius), 0, 1
  )
  scale_factor = 0.7 + (0.3 * radius)
  S = scaling(scale_factor, scale_factor)

  # count radius baru
  R = S @ np.array([radius, 0, 1])
  new_radius = max(1, int(R[0]))

  # Collision (deteksi tabrakan)
  if not paused and  not resting:
    if position[1] + new_radius >= ground_y:
      # posisi bola di lantai
      position[1] = ground_y - new_radius
      #bouncing'
      velocity_y = -velocity_y * bounce_factor
      #bola stop jika gaya pantul melemah
      if abs(velocity_y) < 1:
        velocity_y = 0
        resting = True


  # Representasi objek
  # background
  screen.fill(BACKGROUND)
  # lantai
  pygame.draw .line(screen, 'BLUE', (0, ground_y), (width  , ground_y), 3)
  # Midpoint circle untuk menggambar bola
  midpoint_crl(screen, RED, position, new_radius)

  # info panel
  font = pygame.font.SysFont(None, 26)
  info = [
    "BOUNCING BALL w. MIDPOINT CIRCLE",
    f"position y : {position[1]:.1f}",
    f"velocity : {velocity_y:.2f}",
    f"Radius : {new_radius}",
    f"Speed : {speed_factor:.1f}",
    "SPACE : pause/ resume",
    "R : Reset",
    "Lshift, Rshift : Speed"
  ] 
  for i, text in enumerate(info):
    label = font.render(text, True, 'BLACK')
    screen.blit(label, (20, 20 + i * 25))
  if paused:
    status = font.render("PAUSED", True, RED)
    screen.blit(status, (650, 20))
  if resting:
    status = font.render("BALL STOPPED - Press R", True, RED)
    screen.blit(status, (550, 50))
  pygame.display.flip()

pygame.quit()



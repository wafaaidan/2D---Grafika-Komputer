import pygame
import math
import numpy as np

# --- DEKLARASI & INISIALISASI YANG KURANG ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Bouncing Ball")
clock = pygame.time.Clock()

# Konstanta Warna
BACKGROUND = (220, 220, 220)
BALL_COLOR = np.array([50, 120, 220])
FLOOR_COLOR = (150, 150, 150)
RED = (255, 0, 0)

# Kamera dan Proyeksi
CAMERA = np.array([0.0, 0.0, -5.0])
FOV = 400.0 # fields of view

def project(point):
    x, y, z = point
    # Cegah pembagian dengan nol atau di belakang kamera
    if z - CAMERA[2] <= 0.1:
        return None
    # Proyeksi perspektif sederhana
    scale = FOV / (z - CAMERA[2])
    proj_x = int(WIDTH / 2 + (x - CAMERA[0]) * scale)
    proj_y = int(HEIGHT / 2 - (y - CAMERA[1]) * scale) # Balik arah y untuk pygame
    return (proj_x, proj_y)

# Fungsi Matriks Transformasi Homogen 3D
def translation(tx, ty, tz):
    return np.array([
        [1, 0, 0, tx],
        [0, 1, 0, ty],
        [0, 0, 1, tz],
        [0, 0, 0, 1]
    ])
# fungsi rotasi thdp x
def rotation_x(angle):
    rad = np.radians(angle)
    c, s = np.cos(rad), np.sin(rad) # c= cos, s= sin
    return np.array([
        [1, 0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, 0],
        [0, 0, 0, 1]
    ])
# fungsi rotasi thdp y
def rotation_y(angle):
    rad = np.radians(angle)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [c, 0, s, 0],
        [0, 1, 0, 0],
        [-s, 0, c, 0],
        [0, 0, 0, 1]
    ])
# fungsi rotasi thdp z
def rotation_z(angle):
    rad = np.radians(angle)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [c, -s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
# --------------------------------------------

# membuat mesh ball 3d
def create_sphere(radius, segments=32, rings=20):
    vertices = []
    faces = []
    for i in range(rings + 1):
        theta = math.pi * i / rings
        for j in range(segments):
            phi = 2 * math.pi * j / segments
            x = radius * math.sin(theta) * math.cos(phi)
            y = radius * math.cos(theta)
            z = radius * math.sin(theta) * math.sin(phi)
            vertices.append([x, y, z]) # menambah tiap sumbu x, y, z
    for i in range(rings):
        for j in range(segments):
            nj = (j + 1) % segments
            a = i * segments + j
            b = i * segments + nj
            c = (i + 1) * segments + j
            d = (i + 1) * segments + nj
            # urutan faces dibuat menghadap keluar
            faces.append((a, b, c))
            faces.append((b, d, c))
    return np.array(vertices), faces

# membuat bola dan efek fisika
RADIUS = 1.0
vertices, faces = create_sphere(RADIUS)
position = np.array([0.0, 2.5, 3.0])
velocity = np.array([0.0, 0.0, 0.0])
gravity = 9.8
restitution = 0.78
ground_y = -2.5
rotation = 0.0
running = True
paused = False
resting = False

# Lightning
# Posisi arah sumber cahaya
light_direction = np.array([-0.5, 0.8, -0.6])
light_direction = (light_direction / np.linalg.norm(light_direction))

ambient = 0.30
diffuse = 0.70

# Fungsi Flat Shading untuk lightning
def calculate_color(normal):
    # hitung diffuse lightning
    intensity = max(0, np.dot(normal, light_direction))
    # rumus brightness
    brightness = ambient + diffuse * intensity
    # menghitung warna akhir
    final_color = BALL_COLOR * brightness
    return tuple(
        np.clip(final_color, 0, 255).astype(int)
    )

# Fungsi Draw Lantai
def draw_floor():
    floor_points = [
        [-6, ground_y, 0],
        [6, ground_y, 0],
        [6, ground_y, 15],
        [-6, ground_y, 15]
    ]
    projected = [project(p) for p in floor_points]
    if all(p is not None for p in projected):
        pygame.draw.polygon(
            screen, FLOOR_COLOR, projected
        )
        pygame.draw.polygon(
            screen, (70, 80, 95), projected, 2
        )

# Game Loop
while running:
    dt = min(clock.tick(60)/ 1000.0, 0.05)
    #Input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
            if event.key == pygame.K_r:
                position = np.array([0.0, 2.5, 3.0])
                velocity = np.array([0.0, 0.0, 0.0])
                rotation = 0 # digunakan pada shading supaya tidak flat
                resting = False

    # Fisika 3d
    if not paused and not resting:
        #Gravitasi sumbu y negatif
        velocity[1] -= gravity * dt
        #update posisi
        position += velocity * dt
        #Collision dengan floor
        if position[1] - RADIUS <= ground_y:
            position[1] = ground_y + RADIUS
            # bounce
            velocity[1] = -velocity[1] * restitution
            # bola stop jika pantulan kecil
            if abs(velocity[1]) < 0.7:
                velocity[1] = 0
                resting = True
            # Rotasi otomatis
            rotation += 45 * dt  # Dipercepat sedikit agar rotasi terlihat jelas

    # Transformasi 3d
    T = translation(
        position[0],
        position[1],
        position[2]
    )
    Rx = rotation_x(rotation * 0.5)
    Ry = rotation_y(rotation)
    Rz = rotation_z(0)

    # Bola diputar, kemudian dipindah
    M = T @ Ry @ Rx

    homogeneous = np.column_stack([
        vertices,
        np.ones(len(vertices))
    ])
    transformed = (M @ homogeneous.T).T
    world_vertices = transformed[:, :3]

    # Rendering
    screen.fill(BACKGROUND)
    draw_floor()

    # menyimpan data polygon
    render_faces = []
    for face in faces:
        a = world_vertices[face[0]]
        b = world_vertices[face[1]]
        c = world_vertices[face[2]]
        #menghitung normal face
        normal = np.cross(
            b - a,
            c - a
        )
        length = np.linalg.norm(normal)
        if length == 0:
            continue
        normal = normal/ length
        # posisi tengah face
        center = (a + b + c) / 3
        # Backface culling
        view_direction = CAMERA - center
        if np.dot(normal, view_direction) <= 0:
            continue
        # proyeksi vertex
        p1 = project(a)
        p2 = project(b)
        p3 = project(c)
        if None in (p1, p2, p3):
            continue
        # menghitung warna shading
        color = calculate_color(normal)
        # sorting berdasarkan kedalaman (depth)
        depth = center[2]
        render_faces.append(
            (depth, [p1, p2, p3], color)
        )

    # Painter Algorithm
    # polygon jauh digambarlebih dahulu
    render_faces.sort(
        key = lambda item: item[0],
        reverse = True
    )
    # menggambar setiap faces
    for depth, points, color in render_faces:
        pygame.draw.polygon(
            screen,
            color,
            points
        )

    # tambahan informasi
    font = pygame.font.SysFont(None, 24)
    info = [
        "3D Bouncing Ball",
        f"Position: {position.round(2)}",
        f"velocity Y : {velocity[1]: .2f}",
        f"Gravity: {gravity}",
        f"Restitution: {restitution}",
        "SPACE : Pause/ Resume",
        "R: reset"
    ]
    for i, text in enumerate(info):
        label = font.render(text, True, (0, 0, 0))
        screen.blit(label, (20, 20 + i * 25))
    if paused:
        label = font.render("PAUSED", True, RED)
        screen.blit(label, (650, 20))
    if resting:
        label = font.render("BALL STOPPED - Press R", True, (200, 30, 30))
        screen.blit(label, (580, 50))
    pygame.display.flip()

pygame.quit()

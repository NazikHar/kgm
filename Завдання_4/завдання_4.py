import numpy as np
from PIL import Image

# 1. Параметри варіанту та вхідні файли
n = 9
input_filename = "DS9.txt"
projected_dataset_filename = "DS9_projected.txt"
output_image_filename = "DS9_projected.png"

# Розміри полотна для центральної проєкції (960x540 пкс)
width, height = 960, 540

# 2. Отримання перетвореного датасету з лабораторної роботи №3
with open(input_filename, "r", encoding="utf-8") as file:
    points = [list(map(float, line.split())) for line in file if line.strip()]

coords = np.array(points)
hom_2d = np.hstack([coords, np.ones((coords.shape[0], 1))])

xc, yc = 480.0, 480.0
alpha_rad = np.radians(10 * (n + 1))

T_to_origin = np.array([[1, 0, -xc], [0, 1, -yc], [0, 0, 1]], dtype=float)
R = np.array([
    [np.cos(alpha_rad), -np.sin(alpha_rad), 0],
    [np.sin(alpha_rad),  np.cos(alpha_rad), 0],
    [0,                  0,                 1]
], dtype=float)
T_back = np.array([[1, 0, xc], [0, 1, yc], [0, 0, 1]], dtype=float)

M_affine = T_back @ R @ T_to_origin
dataset_lab3 = (hom_2d @ M_affine.T)[:, :2]

# 3. Додавання координати z = 100 та перехід до однорідних 3D-координат (x, y, z, 1)
z_value = 100.0
z_col = np.full((dataset_lab3.shape[0], 1), z_value)
ones_col = np.ones((dataset_lab3.shape[0], 1))
coords_3d_hom = np.hstack([dataset_lab3, z_col, ones_col])

# 4. Знаходження матриці центральної проєкції з точкою сходження (540; 960)
# Проєкція на площину z = 0 із центром проєкціювання C = (xv, yv, -d)
xv, yv = 540.0, 960.0
d = 400.0  # Відстань від центру проєкціювання до площини проєкції z = 0

M_proj = np.array([
    [1,      0,      0, 0],
    [0,      1,      0, 0],
    [xv / d, yv / d, 0, 1 / d],
    [0,      0,      0, 1]
], dtype=float)

print("Матриця центральної проєкції M:")
print(np.round(M_proj, 6))

# 5. Розрахунок нового датасету спроєктованої площини
projected_hom = coords_3d_hom @ M_proj
w = projected_hom[:, 3:4]
projected_2d = projected_hom[:, :2] / w

# Збереження спроєктованого датасету у текстовий файл
np.savetxt(projected_dataset_filename, np.round(projected_2d, 2), fmt="%.2f")

# 6. Відображення нового датасету на полотні 960x540 та збереження у PNG
background_color = (255, 255, 255)
point_color = (0, 0, 255)

image = Image.new("RGB", (width, height), background_color)
pixels = image.load()

for x, y in projected_2d:
    px = int(round(x))
    py = height - 1 - int(round(y))  # Декартова вісь Y вгору -> піксельна Y вниз
    if 0 <= px < width and 0 <= py < height:
        pixels[px, py] = point_color

image.save(output_image_filename)
image.show()
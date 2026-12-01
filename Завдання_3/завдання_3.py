import numpy as np
from PIL import Image

# 1. Вхідні параметри
n = 9
filename = "DS9.txt"
output_filename = "DS9_rotated.png"

width, height = 960, 960
xc, yc = 480.0, 480.0

# Кут повороту в градусах та радіанах: alpha = 10 * (n + 1)
alpha_deg = 10 * (n + 1)
alpha_rad = np.radians(alpha_deg)

# 2. Розрахунок результуючої матриці афінного перетворення:
# M = T(480, 480) * R(alpha) * T(-480, -480)
T_to_origin = np.array([
    [1, 0, -xc],
    [0, 1, -yc],
    [0, 0, 1]
], dtype=float)

R = np.array([
    [np.cos(alpha_rad), -np.sin(alpha_rad), 0],
    [np.sin(alpha_rad),  np.cos(alpha_rad), 0],
    [0,                  0,                 1]
], dtype=float)

T_back = np.array([
    [1, 0, xc],
    [0, 1, yc],
    [0, 0, 1]
], dtype=float)

M = T_back @ R @ T_to_origin

print(f"Кут обертання: {alpha_deg}° ({alpha_rad:.4f} рад)")
print("Результуюча матриця афінного перетворення M:")
print(np.round(M, 6))

# 3. Зчитування датасету з файлу та перехід до однорідних координат (x, y, 1)
with open(filename, "r", encoding="utf-8") as file:
    points = [list(map(float, line.split())) for line in file if line.strip()]

coords = np.array(points)
homogeneous_coords = np.hstack([coords, np.ones((coords.shape[0], 1))])

# 4. Виконання заданого афінного перетворення з датасетом
transformed_coords = homogeneous_coords @ M.T

# 5. Створення полотна 960x960 та відображення точок синім кольором
background_color = (255, 255, 255)
point_color = (0, 0, 255)  # Синій колір (RGB)

image = Image.new("RGB", (width, height), background_color)
pixels = image.load()

for x, y, _ in transformed_coords:
    px = int(round(x))
    py = height - 1 - int(round(y))  # Перехід від декартової осі Y вгору до піксельної Y вниз
    if 0 <= px < width and 0 <= py < height:
        pixels[px, py] = point_color

# 6. Збереження результату у графічний файл та відображення
image.save(output_filename)
image.show()
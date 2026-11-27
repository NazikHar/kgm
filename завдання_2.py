from PIL import Image, ImageDraw

# 1. Параметри полотна та відображення точок
WIDTH, HEIGHT = 960, 540
radius = 1

# 2. Зчитування координат точок із файлу датасету DS9.txt
points = []
with open("DS9.txt", "r", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) == 2:
            points.append((float(parts[0]), float(parts[1])))

# 3. Створення білого полотна 960x540 пікселів та об'єкта для малювання
canvas = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw = ImageDraw.Draw(canvas)

# 4. Перерахунок декартових координат (початок у нижньому лівому куті)
# у растрові координати зображення (початок у верхньому лівому куті) та малювання
for x, y in points:
    ix = round(x)
    iy = round(HEIGHT - 1 - y)

    if 0 <= ix < WIDTH and 0 <= iy < HEIGHT:
        draw.ellipse((ix - radius, iy - radius, ix + radius, iy + radius), fill="black")

# 5. Збереження результату у файл
canvas.save("result_DS9.png")
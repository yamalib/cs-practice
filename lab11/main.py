import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# Задание 1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker="o")

plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)

plt.savefig(charts / "01_library.png", dpi=150, bbox_inches="tight")
# plt.show()
plt.close()

# Задание 2
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(courses, students)

# Добавляем числа над столбцами
ax.bar_label(bars, padding=3)

# Заголовок, подписи осей и границы оси Y
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

plt.savefig(charts / "02_courses.png", dpi=150, bbox_inches="tight")
# plt.show()
plt.close()

# Задание 3
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure(figsize=(8, 5))
plt.hist(travel_minutes, bins=6, edgecolor="black")

plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")
plt.grid(axis="y")

plt.savefig(charts / "03_travel_time.png", dpi=150, bbox_inches="tight")
# plt.show()
plt.close()

# Задание 4
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.figure(figsize=(8, 5))
plt.scatter(study_hours, test_score, s=70, alpha=0.7)

plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")

plt.savefig(charts / "04_study_score.png", dpi=150, bbox_inches="tight")
# plt.show()
plt.close()

# Задание 5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Левая панель (повторяем график из задания 1)
axes[0].plot(days, visitors, marker="o")
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True)

# Правая панель (повторяем столбцы из задания 2)
bars = axes[1].bar(courses, students)
axes[1].bar_label(bars, padding=3)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

# Общий заголовок всей фигуры и выравнивание отступов
fig.suptitle("Данные студенческого кампуса")
plt.tight_layout()

plt.savefig(charts / "05_two_panels.png", dpi=150, bbox_inches="tight")
# plt.show()
plt.close()

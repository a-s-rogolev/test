"""
window_app.py — первое приложение: пустое окно.

Запуск на Windows:
    python window_app.py
или двойным кликом по файлу (если Python ассоциирован с .py).

Tkinter входит в стандартную библиотеку Python для Windows,
поэтому устанавливать ничего не нужно.
"""

import tkinter as tk


def main() -> None:
    # Создаём главное окно приложения
    root = tk.Tk()

    # Заголовок окна
    root.title("Моё первое окно")

    # Размеры окна (ширина x высота) и центрирование на экране
    width, height = 640, 480
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    x = (screen_w - width) // 2
    y = (screen_h - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")

    # Минимальный размер окна (чтобы пользователь не «схлопнул» его полностью)
    root.minsize(320, 240)

    # Бесконечный цикл обработки событий (клики, закрытие, перерисовка...)
    root.mainloop()


if __name__ == "__main__":
    main()

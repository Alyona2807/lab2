"""Точка входа в приложение Папоротник Барнсли."""

import tkinter as tk
from src.app_gui import FernApp


def main() -> None:
    """Инициализирует главное окно и запускает цикл событий."""
    root = tk.Tk()
    FernApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

"""Графический интерфейс и анимация построения фрактала на базе Tkinter."""

import random
import tkinter as tk
from tkinter import ttk
from src.config import (
    BG_COLOR,
    CANVAS_HEIGHT,
    CANVAS_WIDTH,
    COLOR_SCHEMES,
    DEFAULT_POINTS_PER_FRAME,
    FRAME_DELAY_MS,
    MAX_POINTS,
    PLANT_PRESETS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from src.fern_model import BarnsleyFernModel


class FernApp:
    """Главное окно приложения с холстом и панелью управления."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Лабораторная работа №2 — Папоротник Барнсли")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)

        self.model = BarnsleyFernModel()
        self.is_paused = False
        self.points_per_frame = DEFAULT_POINTS_PER_FRAME
        self.current_palette = COLOR_SCHEMES["Изумрудный лес"]

        self._setup_ui()
        self._bind_events()
        self._animate()

    def _setup_ui(self) -> None:
        """Создает холст и виджеты управления."""
        self.canvas = tk.Canvas(
            self.root,
            width=CANVAS_WIDTH,
            height=CANVAS_HEIGHT,
            bg=BG_COLOR,
            highlightthickness=0,
        )
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)

        control_frame = ttk.Frame(self.root, padding=15)
        control_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        ttk.Label(control_frame, text="Вид растения:", font=("Arial", 10, "bold")).pack(
            anchor=tk.W, pady=(0, 5)
        )
        self.preset_var = tk.StringVar(value="Классический Барнсли")
        preset_box = ttk.Combobox(
            control_frame,
            textvariable=self.preset_var,
            values=list(PLANT_PRESETS.keys()),
            state="readonly",
        )
        preset_box.pack(fill=tk.X, pady=(0, 15))
        preset_box.bind("<<ComboboxSelected>>", self._on_preset_change)

        ttk.Label(control_frame, text="Цветовая схема:", font=("Arial", 10, "bold")).pack(
            anchor=tk.W, pady=(0, 5)
        )
        self.color_var = tk.StringVar(value="Изумрудный лес")
        color_box = ttk.Combobox(
            control_frame,
            textvariable=self.color_var,
            values=list(COLOR_SCHEMES.keys()),
            state="readonly",
        )
        color_box.pack(fill=tk.X, pady=(0, 15))
        color_box.bind("<<ComboboxSelected>>", self._on_color_change)

        ttk.Label(control_frame, text="Скорость (точек/кадр):", font=("Arial", 10, "bold")).pack(
            anchor=tk.W, pady=(0, 5)
        )
        self.speed_scale = ttk.Scale(
            control_frame, from_=10, to=600, orient=tk.HORIZONTAL, command=self._on_speed_change
        )
        self.speed_scale.set(DEFAULT_POINTS_PER_FRAME)
        self.speed_scale.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(control_frame, text="Масштаб отрисовки:", font=("Arial", 10, "bold")).pack(
            anchor=tk.W, pady=(0, 5)
        )
        self.zoom_scale = ttk.Scale(
            control_frame, from_=30, to=450, orient=tk.HORIZONTAL, command=self._on_zoom_change
        )
        self.zoom_scale.set(self.model.scale)
        self.zoom_scale.pack(fill=tk.X, pady=(0, 20))

        self.pause_btn = ttk.Button(control_frame, text="Пауза (Space)", command=self.toggle_pause)
        self.pause_btn.pack(fill=tk.X, pady=5)

        reset_btn = ttk.Button(control_frame, text="Сбросить (R)", command=self.reset_canvas)
        reset_btn.pack(fill=tk.X, pady=5)

        self.counter_label = ttk.Label(control_frame, text="Точек: 0", font=("Arial", 10))
        self.counter_label.pack(anchor=tk.W, pady=(25, 0))

    def _bind_events(self) -> None:
        """Привязывает горячие клавиши."""
        self.root.bind("<space>", lambda _: self.toggle_pause())
        self.root.bind("<r>", lambda _: self.reset_canvas())
        self.root.bind("<R>", lambda _: self.reset_canvas())

    def _on_preset_change(self, _event: tk.Event) -> None:
        self.model.set_preset(self.preset_var.get())
        self.zoom_scale.set(self.model.scale)
        self.canvas.delete("all")

    def _on_color_change(self, _event: tk.Event) -> None:
        self.current_palette = COLOR_SCHEMES[self.color_var.get()]
        self.reset_canvas()

    def _on_speed_change(self, value: str) -> None:
        self.points_per_frame = int(float(value))

    def _on_zoom_change(self, value: str) -> None:
        self.model.scale = float(value)
        self.reset_canvas()

    def toggle_pause(self) -> None:
        """Переключает состояние паузы."""
        self.is_paused = not self.is_paused
        self.pause_btn.config(text="Продолжить (Space)" if self.is_paused else "Пауза (Space)")

    def reset_canvas(self) -> None:
        """Очищает холст и начинает построение заново."""
        self.canvas.delete("all")
        self.model.reset()
        self.counter_label.config(text="Точек: 0")

    def _animate(self) -> None:
        """Отрисовывает очередную партию точек фрактала."""
        if not self.is_paused and self.model.points_count < MAX_POINTS:
            center_x = CANVAS_WIDTH / 2
            base_y = CANVAS_HEIGHT - self.model.offset_y

            for _ in range(self.points_per_frame):
                fx, fy = self.model.next_point()
                px = center_x + fx * self.model.scale
                py = base_y - fy * self.model.scale
                color = random.choice(self.current_palette)
                self.canvas.create_rectangle(px, py, px + 1, py + 1, outline=color, fill=color)

            self.counter_label.config(text=f"Точек: {self.model.points_count}")

        self.root.after(FRAME_DELAY_MS, self._animate)

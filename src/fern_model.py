"""Математическая модель итеративной системы функций (IFS)."""

import random
from typing import List, Tuple
from src.config import PLANT_PRESETS


class BarnsleyFernModel:
    """Вычисляет координаты точек фрактала по заданным аффинным преобразованиям."""

    def __init__(self, preset_name: str = "Классический Барнсли") -> None:
        self.x: float = 0.0
        self.y: float = 0.0
        self.points_count: int = 0
        self.preset_name: str = preset_name
        self.transforms: List[Tuple[float, ...]] = []
        self.scale: float = 60.0
        self.offset_y: float = 30.0
        self.set_preset(preset_name)

    def set_preset(self, preset_name: str) -> None:
        """Устанавливает выбранный набор коэффициентов растения и сбрасывает состояние."""
        preset = PLANT_PRESETS[preset_name]
        self.preset_name = preset_name
        self.transforms = preset["transforms"]
        self.scale = preset["scale"]
        self.offset_y = preset["offset_y"]
        self.reset()

    def reset(self) -> None:
        """Сбрасывает текущую точку в начало координат."""
        self.x = 0.0
        self.y = 0.0
        self.points_count = 0

    def next_point(self) -> Tuple[float, float]:
        """Выполняет одну итерацию и возвращает новые математические координаты (x, y)."""
        rand_val = random.random()
        cumulative_prob = 0.0

        for a, b, c, d, e, f, prob in self.transforms:
            cumulative_prob += prob
            if rand_val <= cumulative_prob:
                next_x = a * self.x + b * self.y + e
                next_y = c * self.x + d * self.y + f
                self.x, self.y = next_x, next_y
                break

        self.points_count += 1
        return self.x, self.y

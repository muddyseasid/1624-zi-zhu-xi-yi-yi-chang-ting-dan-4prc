from math import log1p, sqrt


def derive(values: tuple[float, ...]) -> tuple[float, ...]:
    """从设备洗涤工单原始读数生成五个模型轴。"""
    load, water, spin, vibration, cycles, rinse = values
    water_per_load = water / (load + 1.5)
    apparent_imbalance = vibration * (spin / 750.0) ** 2
    fatigue = sqrt(cycles) * log1p(vibration / 4)
    rewash = rinse * (1 + water_per_load / 30)
    initial_stress = load * sqrt(spin) / 24
    return water_per_load, apparent_imbalance, fatigue, rewash, initial_stress

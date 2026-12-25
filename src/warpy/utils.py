import math

from warpy.typing import RGB, NormalisedRGB

RGB_255 = 255.0


def clamp(value, min_val, max_val):
    return max(min(value, max_val), min_val)


def normalise_all(pixels: list[RGB]) -> list[NormalisedRGB]:
    normal = []
    for r, g, b in pixels:
        normal.append([_normalise(r), _normalise(g), _normalise(b)])

    return normal


def denormalise_all(pixels: list[NormalisedRGB]) -> list[RGB]:
    denormal = []
    for r, g, b in pixels:
        denormal.append((_denormalise(r), _denormalise(g), _denormalise(b)))

    return denormal


def _normalise(value: int) -> float:
    return value / RGB_255


def _denormalise(value: float) -> int:
    value = clamp(value, 0, 1)
    return math.floor(value * RGB_255)

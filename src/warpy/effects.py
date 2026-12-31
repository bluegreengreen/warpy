from abc import ABC, abstractmethod

from warpy.typing import NormalisedRGB


class Effect(ABC):
    @abstractmethod
    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        """
        Apply the effect to normalised pixels and return the result.
        """

    def __str__(self):
        return type(self).__name__


class _CrossEffector(Effect):
    """
    Fold RGB channels into each other using a given operation.
    """

    MODE_LEFT = 0
    MODE_RIGHT = 1

    def __init__(self, mode: float) -> "_CrossEffector":
        self.mode = mode

    @abstractmethod
    def _op(self, a: float, b: float) -> float:
        pass

    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        """
        Apply the effect to normalised pixels and return the result.
        """
        new_p = []

        for r, g, b in p:
            new_r = r
            new_g = g
            new_b = b

            if self.mode == self.MODE_RIGHT:
                new_r = self._op(r, g)
                new_g = self._op(g, b)
                new_b = self._op(b, r)
            elif self.mode == self.MODE_LEFT:
                new_r = self._op(r, b)
                new_g = self._op(g, r)
                new_b = self._op(b, g)

            new_p.append([new_r, new_g, new_b])

        return new_p


class Greyscale(Effect):
    MODE_AVG = 0
    MODE_MIN = 1
    MODE_MAX = 2

    def __init__(self, mode: int = MODE_AVG) -> "Greyscale":
        self.mode: int = mode

    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        new_p = []

        for r, g, b in p:
            new_val = 0

            if self.mode == self.MODE_AVG:
                new_val = (r + b + g) / 3.0
            elif self.mode == self.MODE_MIN:
                new_val = min(r, min(g, b))
            elif self.mode == self.MODE_MAX:
                new_val = max(r, max(g, b))

            new_p.append([new_val, new_val, new_val])

        return new_p


class CrossMultiply(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        return a * b


class CrossModulo(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        if b <= 0:
            return a

        return a % b


class CrossDivide(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        if b <= 0:
            return 1

        return a / b


class CrossAdd(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        return a + b


class CrossSubtract(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        return a - b


class CrossExponent(_CrossEffector):
    def _op(self, a: float, b: float) -> float:
        return a**b


class WeightedMultiply(Effect):
    def __init__(self, mul_r: float, mul_g: float, mul_b: float) -> "Greyscale":
        self.mul_r = mul_r
        self.mul_g = mul_g
        self.mul_b = mul_b

    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        new_p = []

        for r, g, b in p:
            new_p.append([r * self.mul_r, g * self.mul_g, b * self.mul_b])

        return new_p


class Invert(Effect):
    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        new_p = []

        for r, g, b in p:
            new_p.append([1 - r, 1 - g, 1 - b])

        return new_p


class Quantize(Effect):
    def __init__(self, step: float) -> "Quantize":
        self.step = step

    def _round_to_step(self, val: float) -> float:
        return round(val / self.step) * self.step

    def apply(self, p: list[NormalisedRGB]) -> list[NormalisedRGB]:
        new_p = []

        for r, g, b in p:
            new_p.append(
                [
                    self._round_to_step(r),
                    self._round_to_step(g),
                    self._round_to_step(b),
                ]
            )

        return new_p

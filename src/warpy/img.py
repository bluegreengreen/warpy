from typing import Optional

from PIL import Image

from warpy.effects import Effect
from warpy.typing import RGB, NormalisedRGB
from warpy.utils import denormalise_all, normalise_all


class Img:
    def __init__(self, size: tuple[int, int], pixels: list[RGB], name="image") -> "Img":
        self.size: tuple[int, int] = size
        self.name: str = name
        self.pn: list[NormalisedRGB] = normalise_all(pixels)

    @classmethod
    def from_file(cls, path: str) -> "Img":
        with Image.open(path).convert("RGB") as img:
            size = img.size
            pixels = list(img.getdata())

        return cls(size, pixels)

    def save(self, path: Optional[str] = None):
        out = Image.new("RGB", self.size)
        out.putdata(denormalise_all(self.pn))

        if path == None:
            path = f"{self.name}.jpg"

        out.save(path)

    def apply(self, effect: Effect):
        self.pn = effect.apply(self.pn)
        self.name += f"_{effect}"

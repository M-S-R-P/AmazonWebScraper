import dataclasses

@dataclasses.dataclass
class Product:
    name: str | None
    price: str | None
    rating: str | None
    image_url: str | None
    url: str | None

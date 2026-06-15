from dataclasses import dataclass


@dataclass
class MenuItem:
    """A single food item that can be purchased (e.g. "Spicy Burger")."""

    name: str
    price: float
    category: str
    popularity_rating: int = 0

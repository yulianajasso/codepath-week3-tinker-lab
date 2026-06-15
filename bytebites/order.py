from .menu_item import MenuItem


class Order:
    """A single transaction: the selected items and their total cost."""

    def __init__(self, items: list[MenuItem] | None = None):
        self.items: list[MenuItem] = items or []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def calculate_total(self) -> float:
        return sum(item.price for item in self.items)

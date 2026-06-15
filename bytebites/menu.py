from .menu_item import MenuItem


class Menu:
    """The full collection of items for sale. Owns its MenuItem objects."""

    def __init__(self, items: list[MenuItem] | None = None):
        self.items: list[MenuItem] = items or []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def remove_item(self, item: MenuItem) -> None:
        self.items.remove(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [i for i in self.items if i.category.lower() == category.lower()]

    def sort_by_popularity(self) -> list[MenuItem]:
        # Return a new list of items ordered by popularity_rating, highest
        # first, so callers can browse the most popular items. Does not
        # mutate self.items.
        return sorted(self.items, key=lambda i: i.popularity_rating, reverse=True)

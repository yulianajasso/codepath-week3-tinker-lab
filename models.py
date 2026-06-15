"""ByteBites object model.

The four core classes designed in bytebites_design.md:

- MenuItem: a single purchasable food item (name, price, category,
  popularity_rating). The rating is mutable so it can change as items sell.
- Menu:     the full collection of items for sale; owns its MenuItem objects
  (composition) and can filter and sort them.
- Order:    a single transaction holding the MenuItems a customer picked
  (aggregation — it references items, doesn't own them) and computes the total.
- Customer: a real user with a name and a history of past Orders, used to
  verify they are a legitimate user.
"""

from dataclasses import dataclass, field


@dataclass
class MenuItem:
    """A single food item that can be purchased (e.g. "Spicy Burger")."""

    name: str
    price: float
    category: str
    popularity_rating: int = 0


@dataclass
class Menu:
    """The full collection of items for sale. Owns its MenuItem objects."""

    items: list[MenuItem] = field(default_factory=list)

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def remove_item(self, item: MenuItem) -> None:
        self.items.remove(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        # Return a new list of items whose category matches (case-insensitive).
        return [i for i in self.items if i.category.lower() == category.lower()]

    def sort_by_popularity(self) -> list[MenuItem]:
        # Return a new list ordered by popularity_rating, highest first.
        # Does not mutate self.items.
        return sorted(self.items, key=lambda i: i.popularity_rating, reverse=True)


@dataclass
class Order:
    """A single transaction: the selected items and their total cost."""

    items: list[MenuItem] = field(default_factory=list)

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def calculate_total(self) -> float:
        # Sum the price of every item; an empty order totals 0.
        return sum(item.price for item in self.items)


@dataclass
class Customer:
    """A real user of the app. Tracks name and past purchase history."""

    name: str
    purchase_history: list[Order] = field(default_factory=list)

    def add_order(self, order: Order) -> None:
        self.purchase_history.append(order)

    def is_legitimate(self) -> bool:
        # Per the spec, purchase history verifies a real user: a customer is
        # legitimate once they have at least one past order.
        return bool(self.purchase_history)

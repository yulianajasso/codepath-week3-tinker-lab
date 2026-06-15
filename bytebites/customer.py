from .order import Order


class Customer:
    """A real user of the app. Tracks name and past purchase history."""

    def __init__(self, name: str, purchase_history: list[Order] | None = None):
        self.name = name
        self.purchase_history: list[Order] = purchase_history or []

    def add_order(self, order: Order) -> None:
        self.purchase_history.append(order)

    def is_legitimate(self) -> bool:
        """A customer is legitimate if they have at least one past order.

        Per the spec, purchase history is what verifies a real user.
        """
        return bool(self.purchase_history)

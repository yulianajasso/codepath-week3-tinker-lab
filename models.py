"""ByteBites object model.

The four core classes designed in bytebites_design.md:

- MenuItem: a single purchasable food item (name, price, category,
  popularity_rating). The rating is mutable so it can change as items sell.
- Menu:     the full collection of items for sale; owns its MenuItem objects
  (composition) and can filter them by category.
- Order:    a single transaction holding the MenuItems a customer picked
  (aggregation — it references items, doesn't own them) and computes the total.
- Customer: a real user with a name and a history of past Orders, used to
  verify they are a legitimate user.
"""



class MenuItem:
    def __init__(self, name, price, category, popularity_rating):
        self._name = name
        self._price = price
        self._category = category
        self._popularity_rating = popularity_rating

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_category(self):
        return self._category

    def get_popularity_rating(self):
        return self._popularity_rating

    def set_popularity_rating(self, popularity_rating):
        self._popularity_rating = popularity_rating


class Menu:
    def __init__(self):
        self._items = []

    def add_item(self, item):
        self._items.append(item)

    def filter_by_category(self, category):
        return [item for item in self._items if item.get_category() == category]

    def get_items(self):
        return self._items


class Order:
    def __init__(self):
        self._items = []

    def add_item(self, item):
        self._items.append(item)

    def calculate_total(self):
        return sum(item.get_price() for item in self._items)

    def get_items(self):
        return self._items


class Customer:
    def __init__(self, name):
        self._name = name
        self._purchase_history = []

    def get_name(self):
        return self._name

    def get_purchase_history(self):
        return self._purchase_history

    def add_order(self, order):
        self._purchase_history.append(order)

    def is_legitimate(self):
        # The spec verifies real users via their purchase history: a customer
        # is legitimate once they have at least one past order.
        return len(self._purchase_history) > 0


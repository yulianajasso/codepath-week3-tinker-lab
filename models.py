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

# TODO: implement the four classes once you're ready.

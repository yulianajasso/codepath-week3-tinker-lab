from models import Customer, Menu, MenuItem, Order


# --- MenuItem ---------------------------------------------------------------

def test_menu_item_stores_its_fields():
    # A MenuItem keeps the name, price, category, and rating it was given.
    item = MenuItem("Spicy Burger", 8.50, "Mains", popularity_rating=9)
    assert item.name == "Spicy Burger"
    assert item.price == 8.50
    assert item.category == "Mains"
    assert item.popularity_rating == 9


def test_menu_item_rating_defaults_to_zero():
    # A new item with no rating given starts at 0.
    assert MenuItem("Plain Bagel", 1.50, "Sides").popularity_rating == 0


# --- Menu: adding / removing ------------------------------------------------

def test_menu_add_item():
    # Adding an item appends it to the menu.
    menu = Menu()
    burger = MenuItem("Spicy Burger", 8.50, "Mains")
    menu.add_item(burger)
    assert menu.items == [burger]


def test_menu_remove_item():
    # Removing a previously added item leaves the menu empty.
    burger = MenuItem("Spicy Burger", 8.50, "Mains")
    menu = Menu([burger])
    menu.remove_item(burger)
    assert menu.items == []


# --- Menu: filtering --------------------------------------------------------

def test_filter_returns_only_matching_category():
    # Filtering "Drinks" returns only the drink items.
    soda = MenuItem("Large Soda", 2.00, "Drinks")
    cake = MenuItem("Cheesecake", 5.00, "Desserts")
    menu = Menu([soda, cake])
    assert menu.filter_by_category("Drinks") == [soda]


def test_filter_is_case_insensitive():
    # Filtering "drinks" still matches an item categorized "Drinks".
    soda = MenuItem("Large Soda", 2.00, "Drinks")
    menu = Menu([soda])
    assert menu.filter_by_category("drinks") == [soda]


def test_filter_unknown_category_returns_empty():
    # Filtering a category no item has returns an empty list, not a crash.
    menu = Menu([MenuItem("Large Soda", 2.00, "Drinks")])
    assert menu.filter_by_category("Sides") == []


def test_filter_does_not_mutate_menu():
    # Filtering returns a new list and leaves the menu's items untouched.
    soda = MenuItem("Large Soda", 2.00, "Drinks")
    cake = MenuItem("Cheesecake", 5.00, "Desserts")
    menu = Menu([soda, cake])
    menu.filter_by_category("Drinks")
    assert menu.items == [soda, cake]


# --- Menu: sorting ----------------------------------------------------------

def test_sort_orders_by_popularity_descending():
    # Sorting returns items from highest popularity rating to lowest.
    soda = MenuItem("Large Soda", 2.00, "Drinks", popularity_rating=3)
    burger = MenuItem("Spicy Burger", 8.50, "Mains", popularity_rating=9)
    cake = MenuItem("Cheesecake", 5.00, "Desserts", popularity_rating=5)
    menu = Menu([soda, burger, cake])
    assert menu.sort_by_popularity() == [burger, cake, soda]


def test_sort_does_not_mutate_menu():
    # Sorting returns a new list and leaves the menu's original order intact.
    soda = MenuItem("Large Soda", 2.00, "Drinks", popularity_rating=3)
    burger = MenuItem("Spicy Burger", 8.50, "Mains", popularity_rating=9)
    menu = Menu([soda, burger])
    menu.sort_by_popularity()
    assert menu.items == [soda, burger]


def test_sort_empty_menu_returns_empty():
    # Sorting an empty menu returns an empty list, not a crash.
    assert Menu().sort_by_popularity() == []


# --- Order: total -----------------------------------------------------------

def test_calculate_total_with_multiple_items():
    # An order with an $8.50 burger and a $2.00 soda totals $10.50.
    order = Order()
    order.add_item(MenuItem("Spicy Burger", 8.50, "Mains"))
    order.add_item(MenuItem("Large Soda", 2.00, "Drinks"))
    assert order.calculate_total() == 10.50


def test_order_constructed_with_items():
    # An order can be built directly from a list of selected items.
    soda = MenuItem("Large Soda", 2.00, "Drinks")
    order = Order([soda])
    assert order.items == [soda]
    assert order.calculate_total() == 2.00


def test_order_total_is_zero_when_empty():
    # An order with no items totals 0, not an error.
    assert Order().calculate_total() == 0.0


# --- Customer: history & legitimacy -----------------------------------------

def test_customer_stores_name():
    # A customer keeps the name it was created with.
    assert Customer("Ada").name == "Ada"


def test_add_order_records_to_history():
    # Adding an order appends it to the customer's purchase history.
    customer = Customer("Ada")
    order = Order([MenuItem("Large Soda", 2.00, "Drinks")])
    customer.add_order(order)
    assert customer.purchase_history == [order]


def test_new_customer_is_not_legitimate():
    # A customer with no orders is not yet a verified, legitimate user.
    assert Customer("Ada").is_legitimate() is False


def test_customer_is_legitimate_after_first_order():
    # A customer is legitimate once they have at least one past order,
    # and stays legitimate as more orders are added.
    customer = Customer("Ada")
    customer.add_order(Order([MenuItem("Large Soda", 2.00, "Drinks")]))
    assert customer.is_legitimate() is True
    customer.add_order(Order([MenuItem("Spicy Burger", 8.50, "Mains")]))
    assert customer.is_legitimate() is True

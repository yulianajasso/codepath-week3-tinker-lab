from bytebites import Customer, Menu, MenuItem, Order


def test_menu_item_fields_and_default_rating():
    item = MenuItem("Spicy Burger", 8.50, "Mains")
    assert item.name == "Spicy Burger"
    assert item.price == 8.50
    assert item.category == "Mains"
    assert item.popularity_rating == 0
    item.popularity_rating = 5
    assert item.popularity_rating == 5


def test_menu_add_and_remove_item():
    menu = Menu()
    burger = MenuItem("Spicy Burger", 8.50, "Mains")
    menu.add_item(burger)
    assert menu.items == [burger]
    menu.remove_item(burger)
    assert menu.items == []


def test_menu_filter_by_category_is_case_insensitive():
    soda = MenuItem("Large Soda", 2.00, "Drinks")
    cake = MenuItem("Cheesecake", 5.00, "Desserts")
    menu = Menu([soda, cake])
    assert menu.filter_by_category("drinks") == [soda]
    assert menu.filter_by_category("Desserts") == [cake]
    assert menu.filter_by_category("Sides") == []


def test_menu_sort_by_popularity_descending():
    soda = MenuItem("Large Soda", 2.00, "Drinks", popularity_rating=3)
    burger = MenuItem("Spicy Burger", 8.50, "Mains", popularity_rating=9)
    cake = MenuItem("Cheesecake", 5.00, "Desserts", popularity_rating=5)
    menu = Menu([soda, burger, cake])
    assert menu.sort_by_popularity() == [burger, cake, soda]
    # original order is left untouched
    assert menu.items == [soda, burger, cake]


def test_order_total():
    empty = Order()
    assert empty.calculate_total() == 0.0

    order = Order()
    order.add_item(MenuItem("Spicy Burger", 8.50, "Mains"))
    order.add_item(MenuItem("Large Soda", 2.00, "Drinks"))
    assert order.calculate_total() == 10.50


def test_customer_history_and_legitimacy():
    customer = Customer("Ada")
    assert customer.purchase_history == []
    # No orders yet -> not yet a verified, legitimate user.
    assert customer.is_legitimate() is False
    order = Order([MenuItem("Large Soda", 2.00, "Drinks")])
    customer.add_order(order)
    assert customer.purchase_history == [order]
    # At least one past order verifies the customer.
    assert customer.is_legitimate() is True

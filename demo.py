"""End-to-end demo: build a menu, place an order, record it to a customer."""

from bytebites import Customer, Menu, MenuItem, Order


def main() -> None:
    # Build the menu (Menu owns its items).
    menu = Menu()
    menu.add_item(MenuItem("Spicy Burger", 8.50, "Mains", popularity_rating=9))
    menu.add_item(MenuItem("Large Soda", 2.00, "Drinks", popularity_rating=7))
    menu.add_item(MenuItem("Cheesecake", 5.00, "Desserts", popularity_rating=5))

    # Filtering: items in a single category.
    print("Drinks on the menu:")
    for item in menu.filter_by_category("Drinks"):
        print(f"  - {item.name}: ${item.price:.2f}")

    # Sorting: most popular first (does not reorder the menu itself).
    print("\nMenu by popularity (highest first):")
    for item in menu.sort_by_popularity():
        print(f"  - {item.name} (rating {item.popularity_rating})")

    # A customer picks items into a single order (Order references menu items).
    customer = Customer("Ada")
    # Legitimacy is verified by purchase history, so a brand-new customer is not yet legitimate.
    print(f"\nCustomer '{customer.name}' legitimate before any orders? {customer.is_legitimate()}")

    # Total calculation: sum of the selected items' prices.
    order = Order()
    order.add_item(menu.items[0])  # Spicy Burger
    order.add_item(menu.items[1])  # Large Soda
    print(f"Order total: ${order.calculate_total():.2f}")

    # Record the order to the customer's purchase history.
    customer.add_order(order)
    print(f"{customer.name} now has {len(customer.purchase_history)} order(s) in history.")
    print(f"Customer '{customer.name}' legitimate after first order? {customer.is_legitimate()}")


if __name__ == "__main__":
    main()

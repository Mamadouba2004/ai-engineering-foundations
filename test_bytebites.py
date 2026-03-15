from models import Customer, MenuItem, Menu, Order


def test_order_compute_total_sums_item_prices() -> None:
	items = [
		MenuItem(name="Spicy Burger", price=7.50, category="Entrees", popularity_rating=4.7),
		MenuItem(name="Large Soda", price=2.25, category="Drinks", popularity_rating=4.2),
	]
	order = Order(customer_id=1, selected_items=items)

	total = order.compute_total()

	assert total == 9.75


def test_order_compute_total_empty_order_is_zero() -> None:
	order = Order(customer_id=1, selected_items=[])

	total = order.compute_total()

	assert total == 0.0


def test_menu_filter_by_category_returns_only_matching_items() -> None:
	burger = MenuItem(name="Spicy Burger", price=7.50, category="Entrees", popularity_rating=4.7)
	soda = MenuItem(name="Large Soda", price=2.25, category="Drinks", popularity_rating=4.2)
	shake = MenuItem(name="Chocolate Shake", price=3.25, category="Drinks", popularity_rating=4.9)
	menu = Menu(items=[burger, soda, shake])

	drinks = menu.filter_by_category("Drinks")

	assert drinks == [soda, shake]
	assert all(item.category == "Drinks" for item in drinks)


def test_menu_filter_by_category_no_matches_returns_empty_list() -> None:
	menu = Menu(
		items=[
			MenuItem(name="Spicy Burger", price=7.50, category="Entrees", popularity_rating=4.7),
			MenuItem(name="Large Soda", price=2.25, category="Drinks", popularity_rating=4.2),
		]
	)

	desserts = menu.filter_by_category("Desserts")

	assert desserts == []


def test_menu_sort_by_popularity_returns_new_list_high_to_low() -> None:
	a = MenuItem(name="A", price=1.0, category="X", popularity_rating=1.0)
	b = MenuItem(name="B", price=1.0, category="X", popularity_rating=4.5)
	c = MenuItem(name="C", price=1.0, category="X", popularity_rating=2.0)
	menu = Menu(items=[a, b, c])

	sorted_items = menu.sort_by_popularity()

	# New list (not the same object) and correct order
	assert sorted_items is not menu.items
	assert [item.name for item in sorted_items] == ["B", "C", "A"]
	# Original list not modified
	assert [item.name for item in menu.items] == ["A", "B", "C"]


def test_customer_verify_user_false_when_no_history_true_when_nonempty() -> None:
	customer = Customer(id=1, name="Ada", email="ada@example.com", purchase_history=[])

	assert customer.verify_user() is False

	customer.purchase_history.append(Order(customer_id=customer.id, selected_items=[]))
	assert customer.verify_user() is True
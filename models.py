# ByteBites Models
# -----------------
# Customer: tracks customer info and purchase history
# MenuItem: represents a single food item on the menu
# Menu: manages the full collection of menu items
# Order: groups selected items into a transaction and computes total

from __future__ import annotations

class Customer:
    def __init__(
        self,
        id: int,
        name: str,
        email: str,
        purchase_history: list | None = None,
    ) -> None:
        self.id = id
        self.name = name
        self.email = email
        self.purchase_history = purchase_history if purchase_history is not None else []

    def verify_user(self) -> bool:
        return len(self.purchase_history) > 0


class MenuItem:
    def __init__(
        self,
        name: str,
        price: float,
        category: str,
        popularity_rating: float,
    ) -> None:
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

    def get_details(self) -> str:
        return (
            f"{self.name} (${self.price:.2f}) — "
            f"Category: {self.category}, Popularity: {self.popularity_rating}"
        )
    

class Menu:
    def __init__(self, items: list[MenuItem] | None = None) -> None:
        self.items = items if items is not None else []

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [item for item in self.items if item.category == category]

    def sort_by_popularity(self) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)

    def sort_by_price(self) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.price)

    def get_categories(self) -> list[str]:
        return sorted({item.category for item in self.items})


class Order:
    def __init__(
        self,
        customer_id: int,
        selected_items: list[MenuItem] | None = None,
    ) -> None:
        self.customer_id = customer_id
        self.selected_items = selected_items if selected_items is not None else []

    def compute_total(self) -> float:
        return float(sum(item.price for item in self.selected_items))

    def add_item(self, item: MenuItem) -> None:
        self.selected_items.append(item)

    def remove_item(self, item: MenuItem) -> None:
        if item in self.selected_items:
            self.selected_items.remove(item)
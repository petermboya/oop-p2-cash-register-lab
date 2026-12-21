class CashRegister:
    """Simulates a cash register for an e-commerce site."""

    def __init__(self, discount=0):
        # Percentage off the total (0-100); defaults to 0 if no input
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Discount must be an integer between 0 and 100 (inclusive)
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Add the cost to the total
        self.total += price * quantity
        # Add the item to the items list once per quantity
        for _ in range(quantity):
            self.items.append(item)
        # Record the transaction so it can be voided later
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        # Take the discount percentage off the total
        if self.discount > 0:
            self.total = int(self.total * (100 - self.discount) / 100)
            print(f"After the discount, the total comes to ${self.total}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        # Undo the most recent add_item call
        if len(self.previous_transactions) == 0:
            print("There are no transactions to void.")
            return
        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        for _ in range(last["quantity"]):
            self.items.pop()
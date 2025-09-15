class Medicine:
    def __init__(self, name, category, quantity, expiry_date):
        self.name = name
        self.category = category
        self.quantity = quantity
        self.expiry_date = expiry_date

    def __str__(self):
        return f"{self.name} | {self.category} | Qty: {self.quantity} | Expiry: {self.expiry_date}"

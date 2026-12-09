# client.py
# This file has the Client class (a person who wants to buy or rent)


class Client:
    """Represents a client who is looking for a property."""

    def __init__(self, client_id, name, phone, email, budget, wanted_type):
        """Saves the client details."""
        self.client_id = client_id
        self.name = name
        self.phone = phone
        self.email = email
        self.budget = float(budget)
        self.wanted_type = wanted_type  # e.g. "apartment" or "villa"

    def update_contact(self, new_phone, new_email):
        """Changes the phone number and email of the client."""
        self.phone = new_phone
        self.email = new_email

    def update_budget(self, new_budget):
        """Changes the budget. It can't be zero or negative."""
        new_budget = float(new_budget)
        if new_budget <= 0:
            raise ValueError("Budget must be more than zero")
        self.budget = new_budget

    def can_afford(self, property):
        """Returns True if the property price is inside the budget."""
        return property.price <= self.budget

    def is_good_match(self, property):
        """Checks if the property is available, the right type
        and inside the budget."""
        if not property.is_available():
            return False
        if property.property_type != self.wanted_type:
            return False
        return self.can_afford(property)

    def show_info(self):
        """Prints the client details in one line."""
        print(self.client_id, "|", self.name, "|", self.phone, "|",
              self.email, "| budget:", self.budget, "EGP | wants:",
              self.wanted_type)

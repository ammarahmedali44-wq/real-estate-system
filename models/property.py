# property.py
# This file has the kind of property such as : (a flat, villa, office or land)


class Property:
    """Represents one property that the company sells or rents."""

    def __init__(self, property_id, title, location, property_type,
                 area, price, listing_type, status="available"):
        """Saves the property details."""
        self.property_id = property_id
        self.title = title
        self.location = location
        self.property_type = property_type
        self.area = float(area)
        self.price = float(price)
        self.listing_type = listing_type  # "sale" or "rent"
        self.status = status  # "available", "sold" or "rented"

    def is_available(self):
        """Returns True if the property is still available."""
        if self.status == "available":
            return True
        return False

    def update_price(self, new_price):
        """Changes the price. The price can't be zero or negative."""
        new_price = float(new_price)
        if new_price <= 0:
            raise ValueError("Price must be more than zero")
        self.price = new_price

    def price_per_meter(self):
        """Returns the price of one square meter."""
        return round(self.price / self.area, 2)

    def close_deal(self):
        """Marks the property as sold or rented."""
        if not self.is_available():
            raise ValueError("This property is already " + self.status)

        if self.listing_type == "sale":
            self.status = "sold"
        else:
            self.status = "rented"

    def show_info(self):
        """Prints the property details in one line."""
        print(self.property_id, "|", self.title, "|", self.location, "|",
              self.property_type, "|", self.area, "m2 |",
              self.price, "EGP |", self.listing_type, "|", self.status)

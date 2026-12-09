# deal.py
# This current  file has deals (when a property is sold or rented)


class Deal:
    """Represents a deal between a client and the company."""

    def __init__(self, deal_id, property, client, agent, amount, date):
        """Saves the deal details. property, client and agent are objects."""
        self.deal_id = deal_id
        self.property = property
        self.client = client
        self.agent = agent
        self.amount = float(amount)
        self.date = date  # as text like "2026-12-03"

    def is_sale(self):
        """Returns True if it is a sale, False if it is a rent."""
        return self.property.listing_type == "sale"

    def calculate_commission(self):
        """Returns the agent commission for this deal."""
        return round(self.amount * self.agent.commission_rate, 2)

    def show_info(self):
        """Prints a short summary of the deal."""
        if self.is_sale():
            deal_type = "SALE"
        else:
            deal_type = "RENT"
        print(self.deal_id, "|", deal_type, "|", self.property.title, "|",
              "client:", self.client.name, "| agent:", self.agent.name,
              "|", self.amount, "EGP |", self.date)

    def to_row(self):
        """Returns the deal as a list, so we can save it in a CSV file."""
        return [self.deal_id, self.property.property_id,
                self.client.client_id, self.agent.agent_id,
                self.amount, self.date]

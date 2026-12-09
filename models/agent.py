# agent.py
# This file has the Agent class (the person who sells the properties)


class Agent:
    """Represents a real estate agent who closes deals."""

    def __init__(self, agent_id, name, phone, commission_rate):
        """Saves the agent details. commission_rate is like 0.02 for 2%."""
        self.agent_id = agent_id
        self.name = name
        self.phone = phone
        self.commission_rate = float(commission_rate)
        self.deals = []  # empty list, we add deals to it later

    def update_commission_rate(self, new_rate):
        """Changes the commission rate. It must be between 0 and 1."""
        new_rate = float(new_rate)
        if new_rate <= 0 or new_rate >= 1:
            raise ValueError("Commission rate must be between 0 and 1")
        self.commission_rate = new_rate

    def add_deal(self, deal):
        """Adds a closed deal to the agent's list."""
        self.deals.append(deal)

    def deal_count(self):
        """Returns how many deals the agent closed."""
        return len(self.deals)

    def total_sales(self):
        """Returns the total money of all the agent's deals."""
        total = 0
        for deal in self.deals:
            total = total + deal.amount
        return total

    def total_commission(self):
        """Returns how much commission the agent earned."""
        total = 0
        for deal in self.deals:
            total = total + deal.calculate_commission()
        return total

    def show_info(self):
        """Prints the agent details and his numbers."""
        print(self.agent_id, "|", self.name, "|", self.phone, "| rate:",
              self.commission_rate, "| deals:", self.deal_count(),
              "| commission:", self.total_commission(), "EGP")

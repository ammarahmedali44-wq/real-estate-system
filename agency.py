# agency.py
# the main class that holds everything (properties, clients, agents, deals)
# all the work in the menu will go through this class

from models.deal import Deal


class Agency:
    """The real estate company. It keeps all the lists and makes the deals."""

    def __init__(self, name):
        """Starts the agency with empty lists."""
        self.name = name
        self.properties = []
        self.clients = []
        self.agents = []
        self.deals = []

    def add_property(self, property):
        """Adds a new property to the agency."""
        # check first that the id is not used before
        if self.find_property(property.property_id) is not None:
            raise ValueError("There is already a property with id "
                             + property.property_id)
        self.properties.append(property)

    def add_client(self, client):
        """Adds a new client."""
        if self.find_client(client.client_id) is not None:
            raise ValueError("There is already a client with id "
                             + client.client_id)
        self.clients.append(client)

    def add_agent(self, agent):
        """Adds a new agent."""
        if self.find_agent(agent.agent_id) is not None:
            raise ValueError("There is already an agent with id "
                             + agent.agent_id)
        self.agents.append(agent)

    def find_property(self, property_id):
        """Looks for a property by its id. Returns None if not found."""
        for p in self.properties:
            if p.property_id == property_id:
                return p
        return None

    def find_client(self, client_id):
        """Looks for a client by id. Returns None if not found."""
        for c in self.clients:
            if c.client_id == client_id:
                return c
        return None

    def find_agent(self, agent_id):
        """Looks for an agent by id. Returns None if not found."""
        for a in self.agents:
            if a.agent_id == agent_id:
                return a
        return None

    def available_properties(self):
        """Returns a list with only the properties that are not sold
        or rented yet."""
        result = []
        for p in self.properties:
            if p.is_available():
                result.append(p)
        return result

    def make_deal(self, deal_id, property_id, client_id, agent_id, date):
        """Makes a new deal and returns it.

        Raises ValueError if something is wrong (wrong id, no money,
        property already sold...).
        """
        property = self.find_property(property_id)
        client = self.find_client(client_id)
        agent = self.find_agent(agent_id)

        # make sure everything exists before we do anything
        if property is None:
            raise ValueError("Property " + property_id + " not found")
        if client is None:
            raise ValueError("Client " + client_id + " not found")
        if agent is None:
            raise ValueError("Agent " + agent_id + " not found")

        if not client.can_afford(property):
            raise ValueError(client.name + " can't afford this property")

        # this one gives an error by itself if the property is closed
        property.close_deal()

        new_deal = Deal(deal_id, property, client, agent,
                        property.price, date)
        self.deals.append(new_deal)
        agent.add_deal(new_deal)
        return new_deal

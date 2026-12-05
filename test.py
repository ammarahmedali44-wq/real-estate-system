from models.property import Property
from models.client import Client
from models.agent import Agent
from agency import Agency

agency = Agency("Nile Homes")

agency.add_property(Property("P001", "Sea view flat", "Alexandria",
                             "apartment", 120, 2400000, "sale"))
agency.add_property(Property("P002", "Villa with garden", "New Cairo",
                             "villa", 400, 9000000, "sale"))
agency.add_client(Client("C001", "Ahmed Ali", "01012345678",
                         "ahmed@mail.com", 3000000, "apartment"))
agency.add_agent(Agent("A001", "Omar Khaled", "01055555555", 0.02))

print("Available before:", len(agency.available_properties()))

deal = agency.make_deal("D001", "P001", "C001", "A001", "2026-12-05")
print("Deal done:", deal.deal_id, "-", deal.property.title, "->",
      deal.client.name)

print("Available after:", len(agency.available_properties()))

# now the wrong cases
try:
    agency.make_deal("D002", "P999", "C001", "A001", "2026-12-05")
except ValueError as error:
    print("Error:", error)

try:
    agency.make_deal("D003", "P002", "C001", "A001", "2026-12-05")
except ValueError as error:
    print("Error:", error)

try:
    agency.make_deal("D004", "P001", "C001", "A001", "2026-12-05")
except ValueError as error:
    print("Error:", error)

try:
    agency.add_client(Client("C001", "Someone", "0100", "x@mail.com",
                             1000, "villa"))
except ValueError as error:
    print("Error:", error)
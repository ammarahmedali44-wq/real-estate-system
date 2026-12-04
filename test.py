from models.property import Property
from models.client import Client
from models.agent import Agent
from models.deal import Deal

flat = Property("P001", "Sea view flat", "Alexandria", "apartment",
                120, 2400000, "sale")
shop = Property("P002", "Small shop", "Cairo", "office",
                50, 15000, "rent")

c1 = Client("C001", "Ahmed Ali", "01012345678", "ahmed@mail.com",
            3000000, "apartment")
c2 = Client("C002", "Sara Hassan", "01198765432", "sara@mail.com",
            20000, "office")

agent1 = Agent("A001", "Omar Khaled", "01055555555", 0.02)

# first deal: selling the flat
d1 = Deal("D001", flat, c1, agent1, flat.price, "2026-12-03")
flat.close_deal()
agent1.add_deal(d1)

# second deal: renting the shop
d2 = Deal("D002", shop, c2, agent1, shop.price, "2026-12-04")
shop.close_deal()
agent1.add_deal(d2)

d1.show_info()
d2.show_info()
print("Commission from deal 1:", d1.calculate_commission())
agent1.show_info()
print("Total sales:", agent1.total_sales())
print("Row for CSV:", d1.to_row())

try:
    agent1.update_commission_rate(5)
except ValueError as error:
    print("Error:", error)
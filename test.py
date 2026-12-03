from models.property import Property
from models.client import Client

flat = Property("P001", "Sea view flat", "Alexandria", "apartment",
                120, 2400000, "sale")
villa = Property("P002", "Villa with garden", "Cairo", "villa",
                 400, 9000000, "sale")

c1 = Client("C001", "Ahmed Ali", "01012345678", "ahmed@mail.com",
            3000000, "apartment")

c1.show_info()
print("Can afford the flat?", c1.can_afford(flat))
print("Can afford the villa?", c1.can_afford(villa))
print("Is the flat a good match?", c1.is_good_match(flat))
print("Is the villa a good match?", c1.is_good_match(villa))

try:
    c1.update_budget(0)
except ValueError as error:
    print("Error:", error)
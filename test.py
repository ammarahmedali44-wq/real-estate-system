from models.property import Property
from models.client import Client
from models.agent import Agent
from agency import Agency
import storage

# 1) make an agency with some data and save it
agency = Agency("Nile Homes")
agency.add_property(Property("P001", "Sea view flat", "Alexandria",
                             "apartment", 120, 2400000, "sale"))
agency.add_property(Property("P002", "Small shop", "Cairo",
                             "office", 50, 15000, "rent"))
agency.add_client(Client("C001", "Ahmed Ali", "01012345678",
                         "ahmed@mail.com", 3000000, "apartment"))
agency.add_agent(Agent("A001", "Omar Khaled", "01055555555", 0.02))
agency.make_deal("D001", "P001", "C001", "A001", "2026-12-05")

storage.save_all(agency)
print("Saved!")

# 2) make a NEW empty agency and load the data from the files
new_agency = Agency("Nile Homes")
storage.load_all(new_agency)

print("Properties loaded:", len(new_agency.properties))
print("Clients loaded:", len(new_agency.clients))
print("Deals loaded:", len(new_agency.deals))
print("P001 status after loading:", new_agency.find_property("P001").status)
print("Omar's deals:", len(new_agency.find_agent("A001").deals))    
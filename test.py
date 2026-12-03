from models.property import Property

p1 = Property("P001", "Sea view flat", "Alexandria", "apartment",
              120, 2400000, "sale")

p1.show_info()
print("Price per meter:", p1.price_per_meter())

p1.update_price(2500000)
print("New price:", p1.price)

p1.close_deal()
p1.show_info()

# now we try to sell it again, it should give an error
try:
    p1.close_deal()
except ValueError as error:
    print("Error:", error)
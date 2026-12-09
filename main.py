# main.py
# this is the file you run to start the program
# it shows a menu and calls the agency to do the work

from datetime import date

from models.property import Property
from models.client import Client
from models.agent import Agent
from agency import Agency
import storage

PROPERTY_TYPES = ["apartment", "villa", "office", "land"]


def make_id(prefix, items):
    """Makes the next id, like P001, P002... based on how many items
    we have."""
    number = len(items) + 1
    return prefix + str(number).zfill(3)


def ask_number(message):
    """Keeps asking until the user writes a real positive number."""
    while True:
        answer = input(message)
        try:
            number = float(answer)
            if number <= 0:
                print("  The number must be more than zero, try again.")
            else:
                return number
        except ValueError:
            print("  That's not a number, try again.")


def ask_choice(message, options):
    """Keeps asking until the user picks one of the options."""
    while True:
        answer = input(message + " " + str(options) + ": ").strip().lower()
        if answer in options:
            return answer
        print("  Please choose one from the list.")


def show_menu():
    """Prints the main menu."""
    print()
    print("========== REAL ESTATE SYSTEM ==========")
    print("1. Show all properties")
    print("2. Show available properties")
    print("3. Add a property")
    print("4. Change a property price")
    print("5. Show clients")
    print("6. Add a client")
    print("7. Find good properties for a client")
    print("8. Show agents")
    print("9. Add an agent")
    print("10. Make a deal")
    print("11. Show all deals")
    print("12. Report")
    print("0. Save and exit")


def show_properties(property_list):
    """Prints a list of properties or a message if it's empty."""
    if len(property_list) == 0:
        print("No properties to show.")
    for p in property_list:
        p.show_info()


def add_property(agency):
    """Asks the user for the property details and adds it."""
    title = input("Title: ")
    location = input("Location: ")
    property_type = ask_choice("Type", PROPERTY_TYPES)
    area = ask_number("Area (m2): ")
    price = ask_number("Price (EGP): ")
    listing_type = ask_choice("For", ["sale", "rent"])

    new_id = make_id("P", agency.properties)
    agency.add_property(Property(new_id, title, location, property_type,
                                 area, price, listing_type))
    print("Property added with id", new_id)


def change_price(agency):
    """Changes the price of a property that the user chooses."""
    property_id = input("Property id: ").strip().upper()
    p = agency.find_property(property_id)
    if p is None:
        print("No property with this id.")
        return
    new_price = ask_number("New price: ")
    p.update_price(new_price)
    print("Price updated. Price per meter now:", p.price_per_meter())


def add_client(agency):
    """Asks for the client details and adds the client."""
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    budget = ask_number("Budget (EGP): ")
    wanted_type = ask_choice("Looking for", PROPERTY_TYPES)

    new_id = make_id("C", agency.clients)
    agency.add_client(Client(new_id, name, phone, email, budget,
                             wanted_type))
    print("Client added with id", new_id)


def find_for_client(agency):
    """Shows the properties that fit a client (type + budget)."""
    client_id = input("Client id: ").strip().upper()
    c = agency.find_client(client_id)
    if c is None:
        print("No client with this id.")
        return

    found = 0
    for p in agency.properties:
        if c.is_good_match(p):
            p.show_info()
            found = found + 1
    if found == 0:
        print("Sorry, nothing fits", c.name, "right now.")


def add_agent(agency):
    """Asks for the agent details and adds the agent."""
    name = input("Name: ")
    phone = input("Phone: ")
    percent = ask_number("Commission % (for example 2): ")
    new_id = make_id("A", agency.agents)
    try:
        agency.add_agent(Agent(new_id, name, phone, percent / 100))
        print("Agent added with id", new_id)
    except ValueError as error:
        print("Error:", error)


def make_deal(agency):
    """Asks for the ids and makes the deal."""
    property_id = input("Property id: ").strip().upper()
    client_id = input("Client id: ").strip().upper()
    agent_id = input("Agent id: ").strip().upper()
    deal_id = make_id("D", agency.deals)
    today = str(date.today())

    # all the checks are inside make_deal, we just catch the error here
    try:
        deal = agency.make_deal(deal_id, property_id, client_id, agent_id,
                                today)
        print("Deal done!")
        deal.show_info()
        print("Agent commission:", deal.calculate_commission(), "EGP")
    except ValueError as error:
        print("Can't make the deal:", error)


def show_report(agency):
    """Prints a small summary of the business."""
    total = 0
    for d in agency.deals:
        total = total + d.amount

    print("Agency:", agency.name)
    print("Properties:", len(agency.properties),
          "| available:", len(agency.available_properties()))
    print("Clients:", len(agency.clients))
    print("Deals:", len(agency.deals), "| total money:", total, "EGP")
    print("--- agents ---")
    for a in agency.agents:
        a.show_info()


def main():
    """Loads the data, runs the menu, saves when the user exits."""
    agency = Agency("Nile Homes")
    storage.load_all(agency)
    print("Welcome to", agency.name, "!")

    while True:
        show_menu()
        choice = input("Choose: ").strip()

        if choice == "1":
            show_properties(agency.properties)
        elif choice == "2":
            show_properties(agency.available_properties())
        elif choice == "3":
            add_property(agency)
        elif choice == "4":
            change_price(agency)
        elif choice == "5":
            for c in agency.clients:
                c.show_info()
        elif choice == "6":
            add_client(agency)
        elif choice == "7":
            find_for_client(agency)
        elif choice == "8":
            for a in agency.agents:
                a.show_info()
        elif choice == "9":
            add_agent(agency)
        elif choice == "10":
            make_deal(agency)
        elif choice == "11":
            for d in agency.deals:
                d.show_info()
        elif choice == "12":
            show_report(agency)
        elif choice == "0":
            storage.save_all(agency)
            print("Data saved. Bye!")
            break
        else:
            print("Wrong choice, try again.")


# this runs main() only when we start this file directly
if __name__ == "__main__":
    main()

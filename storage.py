# storage.py
# here we save the data to csv files and load it back
# so nothing is lost when we close the program

import csv
import os

from models.property import Property
from models.client import Client
from models.agent import Agent
from models.deal import Deal

DATA_FOLDER = "data"
PROPERTIES_FILE = os.path.join(DATA_FOLDER, "properties.csv")
CLIENTS_FILE = os.path.join(DATA_FOLDER, "clients.csv")
AGENTS_FILE = os.path.join(DATA_FOLDER, "agents.csv")
DEALS_FILE = os.path.join(DATA_FOLDER, "deals.csv")


def write_csv(file_name, header, rows):
    """Writes the header and all the rows into a csv file."""
    with open(file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)


def read_csv(file_name):
    """Reads a csv file and returns the rows without the header.

    If the file is not there yet (first time we run the program)
    it just returns an empty list.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip the header line
            return list(reader)
    except FileNotFoundError:
        print("Note:", file_name, "not found, starting with no data.")
        return []


def save_all(agency):
    """Saves properties, clients, agents and deals to the csv files."""
    # make the data folder if it's not there
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    property_rows = []
    for p in agency.properties:
        property_rows.append([p.property_id, p.title, p.location,
                              p.property_type, p.area, p.price,
                              p.listing_type, p.status])
    write_csv(PROPERTIES_FILE,
              ["id", "title", "location", "type", "area", "price",
               "listing", "status"],
              property_rows)

    client_rows = []
    for c in agency.clients:
        client_rows.append([c.client_id, c.name, c.phone, c.email,
                            c.budget, c.wanted_type])
    write_csv(CLIENTS_FILE,
              ["id", "name", "phone", "email", "budget", "wanted_type"],
              client_rows)

    agent_rows = []
    for a in agency.agents:
        agent_rows.append([a.agent_id, a.name, a.phone, a.commission_rate])
    write_csv(AGENTS_FILE, ["id", "name", "phone", "commission_rate"],
              agent_rows)

    # for deals we only save the ids, not the whole objects
    deal_rows = []
    for d in agency.deals:
        deal_rows.append([d.deal_id, d.property.property_id,
                          d.client.client_id, d.agent.agent_id,
                          d.amount, d.date])
    write_csv(DEALS_FILE,
              ["id", "property_id", "client_id", "agent_id", "amount",
               "date"],
              deal_rows)


def load_all(agency):
    """Loads everything from the csv files into the agency.

    The order matters: deals are loaded last because they need the
    properties, clients and agents to be there first.
    """
    for row in read_csv(PROPERTIES_FILE):
        try:
            p = Property(row[0], row[1], row[2], row[3], row[4], row[5],
                         row[6], row[7])
            agency.properties.append(p)
        except (ValueError, IndexError):
            print("Skipped a broken line in properties file:", row)

    for row in read_csv(CLIENTS_FILE):
        try:
            c = Client(row[0], row[1], row[2], row[3], row[4], row[5])
            agency.clients.append(c)
        except (ValueError, IndexError):
            print("Skipped a broken line in clients file:", row)

    for row in read_csv(AGENTS_FILE):
        try:
            a = Agent(row[0], row[1], row[2], row[3])
            agency.agents.append(a)
        except (ValueError, IndexError):
            print("Skipped a broken line in agents file:", row)

    for row in read_csv(DEALS_FILE):
        try:
            p = agency.find_property(row[1])
            c = agency.find_client(row[2])
            a = agency.find_agent(row[3])
            if p is None or c is None or a is None:
                print("Skipped a deal with missing data:", row)
                continue
            d = Deal(row[0], p, c, a, row[4], row[5])
            agency.deals.append(d)
            a.add_deal(d)
        except (ValueError, IndexError):
            print("Skipped a broken line in deals file:", row)

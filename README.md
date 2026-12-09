# Real Estate Management System

A simple program built for a real estate company. This was my individual project for **B100 – Introduction to Computer Programming with Python** at Gisma University of Applied Sciences.

## The problem

Real estate offices often track their properties, clients and deals in notebooks or messy Excel sheets. This makes it hard to know what's still available or which property fits which client. This program solves that.

## What it does

- Keep track of properties (apartments, villas, offices, land) for sale or rent
- Store client info with their budget and what type of property they want
- Manage agents and their commission rates
- Match clients with properties that fit their budget and preferences
- Make deals (sell or rent) and automatically calculate agent commission
- View a simple business report
- Save everything to CSV files so your data persists after closing

## Requirements

- Python 3.10 or newer
- No extra libraries needed (only `csv`, `os` and `datetime`, which come with Python)

## How to run

1. Clone this repo:
   ```
   git clone https://github.com/ammarahmedali44-wq/real-estate-system.git
   cd real-estate-system
   ```
2. Run it:
   ```
   python main.py
   ```
3. Pick an option from the menu by typing its number and pressing Enter.

The `data` folder and CSV files are created automatically the first time you save.

## Example usage

Adding a property (with some wrong input on purpose):
```
========== REAL ESTATE SYSTEM ==========
1. Show all properties
2. Show available properties
3. Add a property
...
0. Save and exit
Choose: 3
Title: Sea view flat
Location: Alexandria
Type ['apartment', 'villa', 'office', 'land']: castle
  Please choose one from the list.
Type ['apartment', 'villa', 'office', 'land']: apartment
Area (m2): 120
Price (EGP): abc
  That's not a number, try again.
Price (EGP): 2400000
For ['sale', 'rent']: sale
Property added with id P001
```

Making a deal:
```
Choose: 10
Property id: P001
Client id: C001
Agent id: A001
Deal done!
D001 | SALE | Sea view flat | client: Ahmed Ali | agent: Omar Khaled | 2400000.0 EGP | 2026-12-09
Agent commission: 48000.0 EGP
```

Trying to sell the same property again:
```
Choose: 10
Property id: P001
Client id: C001
Agent id: A001
Can't make the deal: This property is already sold
```

## Features

- Menu that keeps running until you choose to exit
- Input validation – asks again if you type text instead of a number, or pick an invalid type
- Error handling – deals with wrong IDs, insufficient budget, already-sold properties and broken CSV lines
- Client matching – shows only available properties of the right type within the client's budget
- Auto-generated IDs (P001, C001, A001, D001) and automatic deal dates
- CSV storage – data loads on startup and saves when you exit

## Files

- `main.py` – starts the program and shows the menu
- `agency.py` – the Agency class, it holds all the lists and makes the deals
- `storage.py` – saves and loads the data from the CSV files
- `test.py` – small tests I used while building the classes
- `models/` – the main classes:
  - `property.py`
  - `client.py`
  - `agent.py`
  - `deal.py`
- `data/` – sample data saved by the program (properties, clients, agents, deals)

## Author

Ammar Ahmed – Gisma University of Applied Sciences

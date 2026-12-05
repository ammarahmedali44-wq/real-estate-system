Real Estate Management System
 A simple program build for a real estate company.This was my individual project for B100 – Introduction to Computer Programming with Python at Gisma University of Applied Sciences.
   
the problem: 
Real estate offices often track their properties, clients, and deals in notebooks or messy Excel sheets. This makes it hard to know what's still available or which property fits which client. This program solves that.

What It Does:

Keep track of properties (apartments, villas, offices, land) for sale or rent

Store client info with their budget and what type of property they want

Manage agents and their commission rates

Match clients with properties that fit their budget and preferences

Make deals (sell or rent) and automatically calculate agent commission

View a simple business report

Save everything to CSV files so your data persists after closing

How to run 
1. clone this repo: 
git clone https://github.com/ammarahmedali44-wq/real-estate-system.git
cd real-estate-system

2. run it:
python main.py

3. Pick an option from the menu by typing its number and click Enter.
       (example)
the data folder and CSV files are created automatically the first time you save.

Adding a property: 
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

Making a deal:
Choose: 10
Property id: P001
Client id: C001
Agent id: A001
Deal done!
D001 | SALE | Sea view flat | client: Ahmed Ali | agent: Omar | 2400000.0 EGP | 2026-12-05
Agent commission: 48000.0 EGP

###Features ###

Menu that keeps running until you choose to exit

Input validation – asks again if you type text instead of a number, or pick an invalid type

Error handling – deals with wrong IDs, insufficient budget, already-sold properties, and broken CSV lines

Client matching – shows only available properties of the right type within the client's budget

Auto-generated IDs (P001, C001, A001, D001) and automatic deal dates

CSV storage – data loads on startup and saves when you exit


Author
Ammar Ahmed – Gisma University of Applied Sciences

Feel free to reach out if you have questions or want to contribute :/
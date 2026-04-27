# SMART PARKING ALLOCATION AND OCCUPANCY ANALYTICS SYSTEM (SPAOAS)

## Overview
The Smart Parking Allocation and Occupancy Analytics System (SPAOAS) is a Python-based application designed to efficiently manage parking spaces and analyze their usage.

The system allows users to add, view, update, and allocate parking slots in an organized manner. It improves parking efficiency by providing real-time (simulated) slot availability and reducing manual effort.

The project is developed using Object-Oriented Programming (OOP) concepts and uses CSV files for data storage. It also includes analytics using NumPy, reporting using Pandas, and visualization using Matplotlib.

---

## Features
- Add new parking slots
- View all parking slots in tabular format
- Update slot status (Free / Occupied)
- Allocate slots based on type
- Store data using CSV files
- Perform occupancy analysis
- Generate reports
- Display charts

---

## Technologies Used
- Python 3
- NumPy
- Pandas
- Matplotlib
- CSV File Handling

---

## Project Structure
SPAOAS/
│── main.py
│── slots.csv
│── logs.csv
│── README.md

---

## How to Run

1. Clone the repository:
git clone https://github.com/your-username/spaoas.git

2. Open the project folder:
cd spaoas

3. Install required libraries:
pip install numpy pandas matplotlib

4. Run the program:
python main.py

---

## Menu Options

SMART PARKING SYSTEM
1. Add Slot
2. View Slots
3. Update Slot
4. Allocate Slot
5. Analytics
6. Reports
7. Charts
8. Exit

---

## Sample Output

View Slots:
ID        TYPE           STATUS
-----------------------------------
1         EV             Free
2         Regular        Free

Update Slot:
ID: 1
New Status: Occupied
Slot status updated

Allocate Slot:
Type: Regular
Allocated Slot ID: 2

Analytics:
PARKING STATISTICS
-----------------------------------
Total Slots       : 2
Occupied Slots    : 2
Free Slots        : 0
Occupancy %       : 100.00

---

## Objective
To develop a system that efficiently manages parking slots, reduces manual effort, and provides insights through data analysis.

---

## Future Enhancements
- IoT-based parking system
- Web or mobile application
- Online booking system
- Advanced analytics

---


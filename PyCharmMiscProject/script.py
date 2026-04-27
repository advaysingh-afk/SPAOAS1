import csv
import os
from datetime import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


SLOTS_FILE = "slots.csv"
LOGS_FILE = "logs.csv"


# ---------------- SLOT CLASS ---------------- #
class Slot:
    def __init__(self, slot_id, slot_type, status):
        self.id = slot_id
        self.type = slot_type
        self.status = status

    def display(self):
        print(f"{self.id:<10}{self.type:<15}{self.status:<10}")


# ---------------- PARKING SYSTEM CLASS ---------------- #
class ParkingSystem:
    def __init__(self):
        self.slots = []
        self.logs = []
        self.load_slots()
        self.load_logs()

    # ---------------- ADD SLOT ---------------- #
    def add_slot(self):
        try:
            slot_id = int(input("Enter Slot ID: "))
            if slot_id <= 0:
                print("Invalid Slot ID")
                return

            slot_type = input("Enter Slot Type (Regular / EV / Accessible): ")
            slot_status = input("Enter Slot Status (Free / Occupied): ")

            slot = Slot(slot_id, slot_type, slot_status)
            self.slots.append(slot)

            self.save_slots()
            print("Slot added successfully")

        except ValueError:
            print("Invalid input")

    # ---------------- VIEW SLOTS ---------------- #
    def view_slots(self):
        if not self.slots:
            print("No parking slots available")
            return

        print("\nID        TYPE           STATUS")
        print("-----------------------------------")
        for slot in self.slots:
            slot.display()

    # ---------------- UPDATE SLOT ---------------- #
    def update_slot(self):
        try:
            slot_id = int(input("ID: "))
            new_status = input("New Status: ")

            for slot in self.slots:
                if slot.id == slot_id:
                    slot.status = new_status
                    self.save_slots()

                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.logs.append((slot_id, new_status, timestamp))
                    self.save_logs()

                    print("Slot status updated")
                    return

            print("Slot not found")

        except ValueError:
            print("Invalid input")

    # ---------------- ALLOCATE SLOT ---------------- #
    def allocate_slot(self):
        slot_type = input("Type: ")

        for slot in self.slots:
            if slot.type.lower() == slot_type.lower() and slot.status.lower() == "free":
                slot.status = "Occupied"
                self.save_slots()

                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.logs.append((slot.id, "Occupied", timestamp))
                self.save_logs()

                print(f"Allocated Slot ID: {slot.id}")
                return

        print("No available slot found")

    # ---------------- ANALYTICS ---------------- #
    def analytics(self):
        if not self.slots:
            print("No parking data available")
            return

        statuses = [1 if s.status.lower() == "occupied" else 0 for s in self.slots]
        arr = np.array(statuses)

        total = len(arr)
        occupied = np.sum(arr)
        free = total - occupied

        percent = (occupied / total) * 100

        print("\nPARKING STATISTICS")
        print("-----------------------------------")
        print(f"Total Slots       : {total}")
        print(f"Occupied Slots    : {occupied}")
        print(f"Free Slots        : {free}")
        print(f"Occupancy %       : {percent:.2f}")

    # ---------------- REPORTS ---------------- #
    def reports(self):
        if not self.slots:
            print("No data found. Add slots first.")
            return

        data = {
            "ID": [s.id for s in self.slots],
            "Type": [s.type for s in self.slots],
            "Status": [s.status for s in self.slots]
        }

        df = pd.DataFrame(data)

        print("\nSLOT TYPE USAGE")
        print("-----------------------------------")
        print(df.groupby("Type").size())

        print("\nOCCUPANCY STATUS COUNT")
        print("-----------------------------------")
        print(df["Status"].value_counts())

    # ---------------- CHARTS ---------------- #
    def charts(self):
        if not self.slots:
            print("No data available")
            return

        total = len(self.slots)
        occupied = sum(1 for s in self.slots if s.status.lower() == "occupied")
        free = total - occupied

        labels = ["Occupied", "Free", "Total Slots"]
        values = [occupied, free, total]

        plt.bar(labels, values)
        plt.title("Parking Statistics")
        plt.xlabel("Category")
        plt.ylabel("Count")
        plt.show()

    # ---------------- FILE HANDLING ---------------- #
    def save_slots(self):
        with open(SLOTS_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "type", "status"])
            for s in self.slots:
                writer.writerow([s.id, s.type, s.status])

    def load_slots(self):
        if not os.path.exists(SLOTS_FILE):
            return

        with open(SLOTS_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.slots.append(
                    Slot(int(row["id"]), row["type"], row["status"])
                )

    def save_logs(self):
        with open(LOGS_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["slot_id", "status", "time"])
            for log in self.logs:
                writer.writerow(log)

    def load_logs(self):
        if not os.path.exists(LOGS_FILE):
            return

        with open(LOGS_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.logs.append(
                    (row["slot_id"], row["status"], row["time"])
                )


# ---------------- MAIN MENU ---------------- #
def main():
    system = ParkingSystem()

    while True:
        print("\nSMART PARKING SYSTEM")
        print("1. Add Slot")
        print("2. View Slots")
        print("3. Update Slot")
        print("4. Allocate Slot")
        print("5. Analytics")
        print("6. Reports")
        print("7. Charts")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            system.add_slot()

        elif choice == "2":
            system.view_slots()

        elif choice == "3":
            system.update_slot()

        elif choice == "4":
            system.allocate_slot()

        elif choice == "5":
            system.analytics()

        elif choice == "6":
            system.reports()

        elif choice == "7":
            system.charts()

        elif choice == "8":
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
"""
Assignment 2 - Menu driven program with a class doing CRUD on a CSV file
(employee table), using plain file handling (csv module).
"""

import csv
import os


class EmployeeCSV:
    FIELDS = ["emp_id", "name", "department", "salary"]

    def __init__(self, filename="employees.csv"):
        self.filename = filename
        # create the file with a header row if it isn't there yet
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as f:
                csv.writer(f).writerow(self.FIELDS)

    def _read_all(self):
        with open(self.filename, newline="") as f:
            return list(csv.DictReader(f))

    def _write_all(self, rows):
        with open(self.filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    # ---- Create ----
    def add(self, emp_id, name, department, salary):
        rows = self._read_all()
        if any(r["emp_id"] == str(emp_id) for r in rows):
            print("Employee ID already exists.")
            return False
        rows.append({"emp_id": emp_id, "name": name,
                     "department": department, "salary": salary})
        self._write_all(rows)
        return True

    # ---- Read ----
    def get_all(self):
        return self._read_all()

    def get_one(self, emp_id):
        for r in self._read_all():
            if r["emp_id"] == str(emp_id):
                return r
        return None

    # ---- Update ----
    def update(self, emp_id, name=None, department=None, salary=None):
        rows = self._read_all()
        for r in rows:
            if r["emp_id"] == str(emp_id):
                if name:
                    r["name"] = name
                if department:
                    r["department"] = department
                if salary:
                    r["salary"] = salary
                self._write_all(rows)
                return True
        return False

    # ---- Delete ----
    def delete(self, emp_id):
        rows = self._read_all()
        remaining = [r for r in rows if r["emp_id"] != str(emp_id)]
        if len(remaining) == len(rows):
            return False
        self._write_all(remaining)
        return True


def show(rows):
    if not rows:
        print("No records found.")
        return
    print(f"{'ID':<8}{'Name':<20}{'Department':<16}{'Salary':>10}")
    print("-" * 54)
    for r in rows:
        print(f"{r['emp_id']:<8}{r['name']:<20}{r['department']:<16}{r['salary']:>10}")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt, allow_blank=False):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return None
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def main():
    db = EmployeeCSV()
    while True:
        print("\n--- Employee Management (CSV) ---")
        print("1. Add employee")
        print("2. View all employees")
        print("3. Search employee by ID")
        print("4. Update employee")
        print("5. Delete employee")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            emp_id = read_int("ID: ")
            name = input("Name: ").strip()
            dept = input("Department: ").strip()
            salary = read_float("Salary: ")
            if db.add(emp_id, name, dept, salary):
                print("Employee added.")
        elif choice == "2":
            show(db.get_all())
        elif choice == "3":
            emp = db.get_one(read_int("ID: "))
            show([emp] if emp else [])
        elif choice == "4":
            emp_id = read_int("ID to update: ")
            print("Leave a field blank to keep the old value.")
            name = input("New name: ").strip()
            dept = input("New department: ").strip()
            salary = read_float("New salary: ", allow_blank=True)
            ok = db.update(emp_id, name, dept, salary)
            print("Updated." if ok else "No employee with that ID.")
        elif choice == "5":
            ok = db.delete(read_int("ID to delete: "))
            print("Deleted." if ok else "No employee with that ID.")
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Invalid choice, pick 1-6.")


if __name__ == "__main__":
    main()

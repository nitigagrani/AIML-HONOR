"""
Assignment 3 - Menu driven program with a class doing CRUD on a database
(employee table). Uses SQLite so no server setup is needed.
"""

import sqlite3


class EmployeeDB:
    def __init__(self, db_name="employees.db"):
        self.conn = sqlite3.connect(db_name)
        self.cur = self.conn.cursor()
        self.cur.execute(
            """CREATE TABLE IF NOT EXISTS employee (
                   emp_id     INTEGER PRIMARY KEY,
                   name       TEXT NOT NULL,
                   department TEXT,
                   salary     REAL
               )"""
        )
        self.conn.commit()

    def add(self, emp_id, name, department, salary):
        try:
            self.cur.execute("INSERT INTO employee VALUES (?, ?, ?, ?)",
                             (emp_id, name, department, salary))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False  # duplicate id

    def get_all(self):
        self.cur.execute("SELECT * FROM employee ORDER BY emp_id")
        return self.cur.fetchall()

    def get_one(self, emp_id):
        self.cur.execute("SELECT * FROM employee WHERE emp_id = ?", (emp_id,))
        return self.cur.fetchone()

    def update(self, emp_id, name, department, salary):
        old = self.get_one(emp_id)
        if old is None:
            return False
        # keep old value wherever the user left things blank
        name = name or old[1]
        department = department or old[2]
        salary = old[3] if salary is None else salary
        self.cur.execute(
            "UPDATE employee SET name=?, department=?, salary=? WHERE emp_id=?",
            (name, department, salary, emp_id))
        self.conn.commit()
        return True

    def delete(self, emp_id):
        self.cur.execute("DELETE FROM employee WHERE emp_id = ?", (emp_id,))
        self.conn.commit()
        return self.cur.rowcount > 0

    def close(self):
        self.conn.close()


def show(rows):
    if not rows:
        print("No records found.")
        return
    print(f"{'ID':<8}{'Name':<20}{'Department':<16}{'Salary':>10}")
    print("-" * 54)
    for emp_id, name, dept, salary in rows:
        print(f"{emp_id:<8}{name:<20}{dept:<16}{salary:>10.2f}")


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
    db = EmployeeDB()
    while True:
        print("\n--- Employee Management (Database) ---")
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
            print("Employee added." if db.add(emp_id, name, dept, salary)
                  else "That ID already exists.")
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
            print("Updated." if db.update(emp_id, name, dept, salary)
                  else "No employee with that ID.")
        elif choice == "5":
            print("Deleted." if db.delete(read_int("ID to delete: "))
                  else "No employee with that ID.")
        elif choice == "6":
            db.close()
            print("Bye!")
            break
        else:
            print("Invalid choice, pick 1-6.")


if __name__ == "__main__":
    main()

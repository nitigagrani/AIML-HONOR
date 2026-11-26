"""
Assignment 4 - Menu driven program for CRUD on the employee table
using pandas (data is stored in a CSV file, no class needed).
"""

import os
import pandas as pd

FILE = "employees_pd.csv"
COLUMNS = ["emp_id", "name", "department", "salary"]


def load():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=COLUMNS)


def save(df):
    df.to_csv(FILE, index=False)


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


def add_employee(df):
    emp_id = read_int("ID: ")
    if (df["emp_id"] == emp_id).any():
        print("That ID already exists.")
        return df
    name = input("Name: ").strip()
    dept = input("Department: ").strip()
    salary = read_float("Salary: ")
    df.loc[len(df)] = [emp_id, name, dept, salary]
    save(df)
    print("Employee added.")
    return df


def view_all(df):
    if df.empty:
        print("No records found.")
    else:
        print(df.sort_values("emp_id").to_string(index=False))


def search(df):
    result = df[df["emp_id"] == read_int("ID: ")]
    if result.empty:
        print("No employee with that ID.")
    else:
        print(result.to_string(index=False))


def update_employee(df):
    emp_id = read_int("ID to update: ")
    mask = df["emp_id"] == emp_id
    if not mask.any():
        print("No employee with that ID.")
        return df
    print("Leave a field blank to keep the old value.")
    name = input("New name: ").strip()
    dept = input("New department: ").strip()
    salary = read_float("New salary: ", allow_blank=True)
    if name:
        df.loc[mask, "name"] = name
    if dept:
        df.loc[mask, "department"] = dept
    if salary is not None:
        df.loc[mask, "salary"] = salary
    save(df)
    print("Updated.")
    return df


def delete_employee(df):
    emp_id = read_int("ID to delete: ")
    if not (df["emp_id"] == emp_id).any():
        print("No employee with that ID.")
        return df
    df = df[df["emp_id"] != emp_id].reset_index(drop=True)
    save(df)
    print("Deleted.")
    return df


def main():
    df = load()
    while True:
        print("\n--- Employee Management (pandas) ---")
        print("1. Add employee")
        print("2. View all employees")
        print("3. Search employee by ID")
        print("4. Update employee")
        print("5. Delete employee")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            df = add_employee(df)
        elif choice == "2":
            view_all(df)
        elif choice == "3":
            search(df)
        elif choice == "4":
            df = update_employee(df)
        elif choice == "5":
            df = delete_employee(df)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Invalid choice, pick 1-6.")


if __name__ == "__main__":
    main()

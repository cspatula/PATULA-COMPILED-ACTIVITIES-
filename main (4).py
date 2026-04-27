import json.py
import json
from pathlib import Path

script_path = Path(__file__)
script_dir = script_path.parent
json_file = script_dir / 'database.json'


def load_file(filename=json_file):
    with open(filename, 'r') as file:
        return json.load(file)


def save_file(data, filename=json_file):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)


def create_info(key, value):
    data = load_file()
    data[key] = value
    save_file(data)


def create_snack(name, category, price):
    data = load_file()

    if "snacks" in data:
        snack_id = len(data["snacks"]) + 1
        snack = {
            "snack_id": snack_id,
            "name": name,
            "category": category,
            "price": price
        }
        data["snacks"].append(snack)
    else:
        print("Missing 'snacks' key in database.")
    save_file(data)


def create_student(name, grade_level):
    data = load_file()

    if "students" in data:
        student_id = len(data["students"]) + 1
        student = {
            "student_id": student_id,
            "name": name,
            "grade_level": grade_level
        }
        data["students"].append(student)
    else:
        print("Missing 'students' key in database.")
    save_file(data)


def create_sale(student_id, snack_id, quantity, total_price, date, day):
    data = load_file()

    if "sales" in data:
        sale_id = len(data["sales"]) + 1
        sale = {
            "sale_id": sale_id,
            "student_id": student_id,
            "snack_id": snack_id,
            "quantity": quantity,
            "total_price": total_price,
            "date": date,
            "day": day
        }
        data["sales"].append(sale)
    else:
        print("Missing 'sales' key in database.")
    save_file(data)


def read_info():
    print(load_file())


def read_snacks_with_category():
    data = load_file()
    print("\nSnacks under 'chips' category:")
    if "snacks" in data:
        for snack in data["snacks"]:
            if snack["category"] == "chips":
                print(snack)
    else:
        print("No 'snacks' key found.")


def read_sales_by_students():
    data = load_file()
    print("\nSales made by Grade 10 students:")
    if "sales" in data and "students" in data:
        grade10_ids = [s["student_id"] for s in data["students"] if s["grade_level"] == 10]
        for sale in data["sales"]:
            if sale["student_id"] in grade10_ids:
                print(sale)
    else:
        print("Missing 'sales' or 'students' keys.")


def read_total_quantity():
    data = load_file()
    print("Total quantity sold today:", end=" ")
    if "sales" in data:
        total_qty = sum(s["quantity"] for s in data["sales"] if s["date"] == "2026-03-16")
        print(total_qty)
    else:
        print("No 'sales' key found.")


def update_snack_price(snack_id, price):
    data = load_file()
    if "snacks" in data:
        for snack in data["snacks"]:
            if snack["snack_id"] == snack_id:
                snack["price"] = price
    else:
        print("No 'snacks' key found.")
    save_file(data)


def update_grade_level(student_id, grade_level):
    data = load_file()
    if "students" in data:
        for student in data["students"]:
            if student["student_id"] == student_id:
                student["grade_level"] = grade_level
    else:
        print("No 'students' key found.")
    save_file(data)


def update_sale_quantity(sale_id, quantity):
    data = load_file()
    if "sales" in data:
        for sale in data["sales"]:
            if sale["sale_id"] == sale_id:
                sale["quantity"] = quantity
    else:
        print("No 'sales' key found.")
    save_file(data)


def remove_snack(snack_id):
    data = load_file()
    if "snacks" in data:
        data["snacks"] = [s for s in data["snacks"] if s["snack_id"] != snack_id]
    save_file(data)


def remove_student(student_id):
    data = load_file()
    if "students" in data:
        data["students"] = [s for s in data["students"] if s["student_id"] != student_id]
    save_file(data)


def remove_sale(sale_id):
    data = load_file()
    if "sales" in data:
        data["sales"] = [s for s in data["sales"] if s["sale_id"] != sale_id]
    save_file(data)


def most_popular_snack():
    data = load_file()
    if "sales" in data and "snacks" in data:
        snack_counter = {}
        for sale in data["sales"]:
            snack_counter[sale["snack_id"]] = snack_counter.get(sale["snack_id"], 0) + 1
        top_snack_id = max(snack_counter, key=snack_counter.get)
        snack_name = next(s["name"] for s in data["snacks"] if s["snack_id"] == top_snack_id)
        print(f"Most Popular Snack: {snack_name} ({snack_counter[top_snack_id]} sales)")
    else:
        print("Missing 'sales' or 'snacks' key.")


def grade_level_most_money():
    data = load_file()
    if "sales" in data and "students" in data:
        student_grade = {s["student_id"]: s["grade_level"] for s in data["students"]}
        grade_spending = {}
        for sale in data["sales"]:
            grade = student_grade.get(sale["student_id"])
            grade_spending[grade] = grade_spending.get(grade, 0) + sale["total_price"]
        top_grade = max(grade_spending, key=grade_spending.get)
        print(f"Grade That Spends The Most: Grade {top_grade} ({grade_spending[top_grade]} total)")
    else:
        print("Missing 'sales' or 'students' key.")


def day_most_sales():
    data = load_file()
    if "sales" in data:
        day_count = {}
        for sale in data["sales"]:
            day_count[sale["day"]] = day_count.get(sale["day"], 0) + 1
        best_day = max(day_count, key=day_count.get)
        print(f"Day With Most Sales: {best_day} ({day_count[best_day]} sales)")
    else:
        print("Missing 'sales' key.")


def student_most_purchases():
    data = load_file()
    if "sales" in data and "students" in data:
        student_names = {s["student_id"]: s["name"] for s in data["students"]}
        purchase_count = {}
        for sale in data["sales"]:
            purchase_count[sale["student_id"]] = purchase_count.get(sale["student_id"], 0) + 1
        top_student = max(purchase_count, key=purchase_count.get)
        print(f"Top Buyer: {student_names[top_student]} ({purchase_count[top_student]} purchases)")
    else:
        print("Missing 'sales' or 'students' key.")


def avg_amount_spent_per_sale():
    data = load_file()
    if "sales" in data:
        avg = sum(s["total_price"] for s in data["sales"]) / len(data["sales"])
        print(f"Average Spending Per Sale: {avg:.2f}")
    else:
        print("Missing 'sales' key.")


def trends():
    data = load_file()

    if "sales" not in data:
        print("No 'sales' key found.")
        return

    daily_totals = {}
    daily_transactions = {}

    for sale in data["sales"]:
        day = sale["day"]
        total = sale["total_price"]
        daily_totals[day] = daily_totals.get(day, 0) + total
        daily_transactions[day] = daily_transactions.get(day, 0) + 1

    print("\n--- Sales Trends ---")
    for day in daily_totals:
        avg_spent = daily_totals[day] / daily_transactions[day]
        print(f"{day}: Total Revenue = {daily_totals[day]}, Average per Sale = {avg_spent:.2f}")

    # Identify the day with highest average spending
    highest_avg_day = max(daily_totals, key=lambda d: daily_totals[d] / daily_transactions[d])
    print(f"\nDay with Highest Average Sale Value: {highest_avg_day}")

    # Check for growth trend over time
    days_order = list(daily_totals.keys())
    if len(days_order) > 1:
        start_day = days_order[0]
        end_day = days_order[-1]
        trend = "increasing" if daily_totals[end_day] > daily_totals[start_day] else "decreasing"
        print(f"Overall Trend: Revenue is {trend} from {start_day} to {end_day}.")
    else:
        print("Not enough data to determine overall trend.")


def query_initiation():
    most_popular_snack()
    grade_level_most_money()
    day_most_sales()
    student_most_purchases()
    avg_amount_spent_per_sale()
    trends()


def main():
   
    create_info("snacks", [])
    create_info("students", [])
    create_info("sales", [])
    create_snack("Piattos", "chips", 20)
    create_snack("Nova", "chips", 18)
    create_snack("Oreo", "cookies", 15)
    create_snack("KitKat", "chocolate", 25)
    create_snack("Skyflakes", "crackers", 12)
    create_student("Alice Cruz", 10)
    create_student("Brian Santos", 9)
    create_student("Carla Reyes", 10)
    create_student("David Lim", 11)
    create_student("Ella Tan", 10)
    create_sale(1, 1, 2, 40, "2026-03-14", "Saturday")
    create_sale(3, 3, 1, 15, "2026-03-14", "Saturday")
    create_sale(2, 2, 3, 54, "2025-03-15", "Sunday")
    create_sale(5, 4, 1, 25, "2026-03-15", "Sunday")
    create_sale(1, 1, 1, 20, "2026-03-16", "Monday")
    create_sale(4, 5, 2, 24, "2026-03-16", "Monday")

    # Reading
    read_snacks_with_category()
    read_sales_by_students()
    read_total_quantity()

    # Queries
    query_initiation()

    # Updating
    update_snack_price(3, 17)
    update_grade_level(4, 10)
    update_sale_quantity(2, 2)

    # Deleting
    remove_snack(2)
    remove_student(1)
    remove_sale(6)

    # Final Read
    read_info()


main()
        
import csv
import hashlib
import json
import math
import os
import sys
from datetime import datetime
from pathlib import Path

for stream in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = Path(__file__).parent
EXPENSES_FILE = BASE_DIR / "expenses.json"
INCOME_FILE = BASE_DIR / "income.json"
USERS_FILE = BASE_DIR / "users.json"

DEFAULT_CATEGORIES = ["Food", "Travel", "Books", "Entertainment", "Utilities", "Other"]
PAYMENT_METHODS = ["Cash", "UPI", "Card", "Bank Transfer", "Other"]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def load_records(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_records(file_path, records):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def prompt_non_empty(prompt_text, default=None):
    suffix = f" [{default}]" if default is not None else ""
    value = input(f"{prompt_text}{suffix}: ").strip()
    if not value and default is not None:
        return default
    if not value:
        print("Input cannot be empty!")
        return None
    return value


def prompt_amount(prompt_text="Enter amount (₹)", default=None):
    suffix = f" [{default:.2f}]" if default is not None else ""
    raw = input(f"{prompt_text}{suffix}: ").strip()
    if not raw and default is not None:
        return default
    try:
        amount = float(raw)
    except ValueError:
        print("Invalid amount!")
        return None
    if not math.isfinite(amount) or amount <= 0:
        print("Amount must be greater than zero!")
        return None
    return amount


def prompt_date(prompt_text="Enter date (YYYY-MM-DD)", default=None):
    fallback = default or datetime.now().strftime("%Y-%m-%d")
    raw = input(f"{prompt_text} [{fallback}]: ").strip()
    value = raw or fallback
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        print("Invalid date format! Use YYYY-MM-DD.")
        return None


def prompt_option(title, options, default=None):
    print(f"\n{title}:")
    for idx, option in enumerate(options, start=1):
        print(f"  {idx}. {option}")
    suffix = f" [{default}]" if default else ""
    choice = input(f"Select option (1-{len(options)}) or type custom{suffix}: ").strip()
    if not choice and default:
        return default
    if choice.isdigit():
        idx = int(choice)
        if 1 <= idx <= len(options):
            return options[idx - 1]
    if choice:
        return choice
    print("Invalid selection!")
    return None


def select_record_index(records, label):
    if not records:
        print(f"\nNo {label} records found.")
        return None
    raw = input(f"\nEnter {label} number to select (1-{len(records)}): ").strip()
    if not raw.isdigit():
        print("Invalid number!")
        return None
    idx = int(raw) - 1
    if not (0 <= idx < len(records)):
        print(f"{label.capitalize()} number out of range!")
        return None
    return idx


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def login():
    users = load_records(USERS_FILE)

    while True:
        clear_screen()
        print("========== EXPENZO-PY ACCESS ==========")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("\nEnter your choice: ").strip()

        if choice == "3":
            clear_screen()
            print("Goodbye!")
            return None

        if choice == "2":
            clear_screen()
            print("========== REGISTER ==========")
            username = input("Choose username (min 2 chars): ").strip()
            password = input("Choose password (min 4 chars): ").strip()

            if len(username) < 2 or len(password) < 4:
                print("\nUsername must be >= 2 chars and password >= 4 chars.")
                pause()
                continue

            if any(u.get("username") == username for u in users):
                print("\nUsername already exists! Please login.")
                pause()
                continue

            users.append({
                "username": username,
                "password_hash": hash_password(password),
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            })
            save_records(USERS_FILE, users)
            print(f"\nAccount created for {username}! Please login.")
            pause()
            continue

        if choice == "1":
            for attempt in range(1, 4):
                clear_screen()
                print("========== EXPENZO-PY LOGIN ==========")
                username = input("Username: ").strip()
                password = input("Password: ").strip()

                matched = next(
                    (
                        u for u in users
                        if u.get("username") == username
                        and u.get("password_hash") == hash_password(password)
                    ),
                    None,
                )
                if matched:
                    print(f"\nWelcome, {username}!")
                    pause()
                    return username

                print(f"\nInvalid username or password (attempt {attempt}/3).")
                pause()

            print("\nToo many failed attempts. Returning to menu...")
            pause()
            continue

        print("\nInvalid choice. Try again.")
        pause()


# ---------- Income Management ----------

def add_income(incomes):
    print("========== ADD INCOME ==========")
    source = prompt_non_empty("Enter income source (e.g., Scholarship, Allowance)")
    if source is None:
        return
    amount = prompt_amount("Enter amount (₹)")
    if amount is None:
        return
    date = prompt_date()
    if date is None:
        return

    incomes.append({"source": source, "amount": amount, "date": date})
    save_records(INCOME_FILE, incomes)
    print("\nIncome added successfully!")


def show_incomes(incomes):
    print("========== INCOME RECORDS ==========")
    if not incomes:
        print("\nNo income records found.")
        return
    for idx, inc in enumerate(incomes, start=1):
        print(f"{idx}. {inc['source']} | ₹{inc['amount']:.2f} | {inc['date']}")


def edit_income(incomes):
    show_incomes(incomes)
    idx = select_record_index(incomes, "income")
    if idx is None:
        return

    current = incomes[idx]
    print("\nLeave blank to keep current value.")
    source = prompt_non_empty("Enter income source", default=current["source"])
    if source is None:
        return
    amount = prompt_amount("Enter amount (₹)", default=current["amount"])
    if amount is None:
        return
    date = prompt_date("Enter date (YYYY-MM-DD)", default=current["date"])
    if date is None:
        return

    incomes[idx] = {"source": source, "amount": amount, "date": date}
    save_records(INCOME_FILE, incomes)
    print("\nIncome updated successfully!")


def delete_income(incomes):
    show_incomes(incomes)
    idx = select_record_index(incomes, "income")
    if idx is None:
        return
    removed = incomes.pop(idx)
    save_records(INCOME_FILE, incomes)
    print(f"\nDeleted income: {removed['source']} (₹{removed['amount']:.2f})")


# ---------- Expense Management ----------

def add_expense(expenses):
    print("========== ADD EXPENSE ==========")
    title = prompt_non_empty("Enter expense title")
    if title is None:
        return
    category = prompt_option("Select Category", DEFAULT_CATEGORIES)
    if category is None:
        return
    payment_method = prompt_option("Select Payment Method", PAYMENT_METHODS)
    if payment_method is None:
        return
    amount = prompt_amount("Enter amount (₹)")
    if amount is None:
        return
    date = prompt_date()
    if date is None:
        return
    description = input("Enter description (optional): ").strip()

    expenses.append({
        "title": title,
        "category": category,
        "payment_method": payment_method,
        "amount": amount,
        "date": date,
        "description": description,
    })
    save_records(EXPENSES_FILE, expenses)
    print("\nExpense added successfully!")


def show_expenses(expenses):
    print("========== EXPENSES ==========")
    if not expenses:
        print("\nNo expenses found.")
        return
    for idx, exp in enumerate(expenses, start=1):
        method = exp.get("payment_method", "N/A")
        desc = f" | {exp['description']}" if exp.get("description") else ""
        print(
            f"{idx}. {exp['title']} | {exp['category']} | {method} | "
            f"₹{exp['amount']:.2f} | {exp['date']}{desc}"
        )


def edit_expense(expenses):
    show_expenses(expenses)
    idx = select_record_index(expenses, "expense")
    if idx is None:
        return

    current = expenses[idx]
    print("\nLeave blank to keep current value.")
    title = prompt_non_empty("Enter expense title", default=current["title"])
    if title is None:
        return
    category = prompt_option("Select Category", DEFAULT_CATEGORIES, default=current["category"])
    if category is None:
        return
    payment_method = prompt_option(
        "Select Payment Method",
        PAYMENT_METHODS,
        default=current.get("payment_method", "Cash"),
    )
    if payment_method is None:
        return
    amount = prompt_amount("Enter amount (₹)", default=current["amount"])
    if amount is None:
        return
    date = prompt_date("Enter date (YYYY-MM-DD)", default=current["date"])
    if date is None:
        return
    current_desc = current.get("description", "")
    desc_input = input(f"Enter description [{current_desc}]: ").strip()
    description = desc_input if desc_input else current_desc

    expenses[idx] = {
        "title": title,
        "category": category,
        "payment_method": payment_method,
        "amount": amount,
        "date": date,
        "description": description,
    }
    save_records(EXPENSES_FILE, expenses)
    print("\nExpense updated successfully!")


def delete_expense(expenses):
    show_expenses(expenses)
    idx = select_record_index(expenses, "expense")
    if idx is None:
        return
    removed = expenses.pop(idx)
    save_records(EXPENSES_FILE, expenses)
    print(f"\nDeleted expense: {removed['title']} (₹{removed['amount']:.2f})")


# ---------- Dashboard, Analytics & Export ----------

def show_dashboard(incomes, expenses, username):
    total_income = sum(item["amount"] for item in incomes)
    total_expense = sum(item["amount"] for item in expenses)
    balance = total_income - total_expense

    print(f"========== DASHBOARD ({username}) ==========")
    print(f"Total Income      : ₹{total_income:.2f}")
    print(f"Total Expenses    : ₹{total_expense:.2f}")
    print(f"Available Balance : ₹{balance:.2f}")

    recent = []
    for inc in incomes:
        recent.append(("INCOME", inc["source"], inc["amount"], inc["date"]))
    for exp in expenses:
        recent.append(("EXPENSE", exp["title"], exp["amount"], exp["date"]))

    recent.sort(key=lambda item: item[3], reverse=True)
    print("\n--- Recent Transactions ---")
    if not recent:
        print("No transactions yet.")
        return
    for kind, label, amount, date in recent[:5]:
        sign = "+" if kind == "INCOME" else "-"
        print(f"[{kind}] {date} | {label} | {sign}₹{amount:.2f}")


def show_analytics(incomes, expenses):
    print("========== ANALYTICS & REPORTS ==========")
    total_income = sum(item["amount"] for item in incomes)
    total_expense = sum(item["amount"] for item in expenses)
    balance = total_income - total_expense

    print("\n--- Income vs Expenses ---")
    print(f"Total Income   : ₹{total_income:.2f}")
    print(f"Total Expenses : ₹{total_expense:.2f}")
    print(f"Net Balance    : ₹{balance:.2f}")
    if total_income > 0:
        ratio = (total_expense / total_income) * 100
        print(f"Spent Ratio    : {ratio:.1f}% of income")

    print("\n--- Category-wise Spending ---")
    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0.0) + exp["amount"]

    if not category_totals:
        print("No expense data available.")
    else:
        for cat, total in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
            print(f"  {cat}: ₹{total:.2f}")

    print("\n--- Monthly Summary (YYYY-MM) ---")
    monthly = {}
    for inc in incomes:
        month = inc["date"][:7]
        monthly.setdefault(month, {"income": 0.0, "expense": 0.0})["income"] += inc["amount"]
    for exp in expenses:
        month = exp["date"][:7]
        monthly.setdefault(month, {"income": 0.0, "expense": 0.0})["expense"] += exp["amount"]

    if not monthly:
        print("No monthly data available.")
    else:
        for month in sorted(monthly.keys(), reverse=True):
            inc_val = monthly[month]["income"]
            exp_val = monthly[month]["expense"]
            print(f"  {month} -> Income: ₹{inc_val:.2f} | Expenses: ₹{exp_val:.2f}")


def export_data(incomes, expenses):
    print("========== EXPORT DATA ==========")
    print("1. Export to JSON (expenzo_export.json)")
    print("2. Export to CSV  (expenzo_export.csv)")
    choice = input("Enter export format (1-2): ").strip()

    if choice == "1":
        out_path = BASE_DIR / "expenzo_export.json"
        payload = {
            "exported_at": datetime.now().isoformat(timespec="seconds"),
            "incomes": incomes,
            "expenses": expenses,
        }
        with open(out_path, "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4, ensure_ascii=False)
        print(f"\nData exported to {out_path.name}!")
    elif choice == "2":
        out_path = BASE_DIR / "expenzo_export.csv"
        with open(out_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Type", "Title/Source", "Category", "Payment Method", "Amount", "Date", "Description"])
            for inc in incomes:
                writer.writerow(["Income", inc["source"], "-", "-", f"{inc['amount']:.2f}", inc["date"], ""])
            for exp in expenses:
                writer.writerow([
                    "Expense",
                    exp["title"],
                    exp["category"],
                    exp.get("payment_method", "N/A"),
                    f"{exp['amount']:.2f}",
                    exp["date"],
                    exp.get("description", ""),
                ])
        print(f"\nData exported to {out_path.name}!")
    else:
        print("\nInvalid export choice!")


def main():
    username = login()
    if not username:
        return

    incomes = load_records(INCOME_FILE)
    expenses = load_records(EXPENSES_FILE)

    actions = {
        "1": lambda: show_dashboard(incomes, expenses, username),
        "2": lambda: add_income(incomes),
        "3": lambda: show_incomes(incomes),
        "4": lambda: edit_income(incomes),
        "5": lambda: delete_income(incomes),
        "6": lambda: add_expense(expenses),
        "7": lambda: show_expenses(expenses),
        "8": lambda: edit_expense(expenses),
        "9": lambda: delete_expense(expenses),
        "10": lambda: show_analytics(incomes, expenses),
        "11": lambda: export_data(incomes, expenses),
    }

    while True:
        clear_screen()
        print(f"========== EXPENZO-PY ({username}) ==========")
        print(" 1. Dashboard")
        print(" 2. Add Income")
        print(" 3. View Income")
        print(" 4. Edit Income")
        print(" 5. Delete Income")
        print(" 6. Add Expense")
        print(" 7. View Expenses")
        print(" 8. Edit Expense")
        print(" 9. Delete Expense")
        print("10. Analytics & Reports")
        print("11. Export Data (JSON/CSV)")
        print("12. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "12":
            clear_screen()
            print("Goodbye!")
            break

        clear_screen()
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Try again.")

        pause()


if __name__ == "__main__":
    main()

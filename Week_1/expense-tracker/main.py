import csv
import os

DATA_FILE = os.path.join("data", "expenses.csv")

def load_expenses(path):
    """Read CSV with csv.DictReader; return list of dicts with float amount."""
    expenses = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            required = {"date", "category", "description", "amount"}
            if not required.issubset(reader.fieldnames or []):
                print(f"Error: CSV must contain columns {sorted(required)}")
                return []
            for line_no, row in enumerate(reader, start=2):
                try:
                    expenses.append({
                        "date": row["date"].strip(),
                        "category": row["category"].strip(),
                        "description": row["description"].strip(),
                        "amount": float(row["amount"]),
                    })
                except (ValueError, KeyError, AttributeError) as e:
                    print(f"Skipping bad row {line_no}: {e}")
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        return []
    return expenses

def total_spent(expenses):
    return sum(e["amount"] for e in expenses)

def totals_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals

def totals_by_month(expenses):
    totals = {}
    for e in expenses:
        month = e["date"][:7]
        totals[month] = totals.get(month, 0) + e["amount"]
    return totals

def biggest_expense(expenses):
    if not expenses:
        return None
    return max(expenses, key=lambda e: e["amount"])

def show_all(expenses):
    print(f"\n{'Date':<12} {'Category':<14} {'Description':<24} {'Amount':>10}")
    print("-" * 62)
    for e in expenses:
        print(f"{e['date']:<12} {e['category']:<14} "
              f"{e['description']:<24} {e['amount']:>10.2f}")

def show_category_totals(expenses):
    print(f"\n{'Category':<14} {'Total':>10}")
    print("-" * 26)
    for cat, amount in sorted(totals_by_category(expenses).items(),
                              key=lambda kv: kv[1], reverse=True):
        print(f"{cat:<14} {amount:>10.2f}")
    print("-" * 26)
    print(f"{'TOTAL':<14} {total_spent(expenses):>10.2f}")

def show_biggest(expenses):
    top = biggest_expense(expenses)
    if top is None:
        print("No expenses.")
        return
    print(f"\nBiggest expense: {top['amount']:.2f} "
          f"({top['category']} - {top['description']} on {top['date']})")

def show_monthly_totals(expenses):
    print(f"\n{'Month':<10} {'Total':>10}")
    print("-" * 22)
    for month, amount in sorted(totals_by_month(expenses).items()):
        print(f"{month:<10} {amount:>10.2f}")

def show_menu():
    print("\n--- Expense Tracker ---")
    print("1) Show all expenses")
    print("2) Totals by category")
    print("3) Biggest expense")
    print("4) Quit")
    print("5) Totals by month (stretch)")

def main():
    expenses = load_expenses(DATA_FILE)
    if not expenses:
        print("No expenses loaded. Check data/expenses.csv.")
        return

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_all(expenses)
        elif choice == "2":
            show_category_totals(expenses)
        elif choice == "3":
            show_biggest(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            show_monthly_totals(expenses)
        else:
            print("Invalid choice, enter 1-5.")

if __name__ == "__main__":
    main()
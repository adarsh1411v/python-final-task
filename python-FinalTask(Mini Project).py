import mysql.connector
from abc import ABC, abstractmethod
from functools import reduce

# DATABASE CONNECTION 
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adarsh_1411",
    port=3306,
    database="daily_expense_tracker"
)
cursor = conn.cursor()


# ABSTRACT CLASS
class Base(ABC):
    @abstractmethod
    def get_details(self):
        pass


# USER CLASS 
class User(Base):
    def __init__(self, name):
        self.name = name   # ENCAPSULATION

    def add_user(self):
        query = "INSERT INTO users (name) VALUES (%s)"
        cursor.execute(query, (self.name,))
        conn.commit()
        print("User created successfully............")

    def get_details(self):  #METHOD OVERRIDING
        print("User Menu")


# EXPENSE CLASS 
class Expense(User):  
    def __init__(self, name):
        super().__init__(name)  #USING SUPER METHOD

    def get_details(self):  #METHOD OVERRIDING
        print("Expense Menu")

    def add_expense(self):
        user_id = int(input("Enter user ID: "))
        amount = float(input("Enter amount: "))
        category = input("Enter category: ").capitalize()
        description = input("Enter description: ").capitalize()
        date = input("Enter date (YYYY-MM-DD): ")

        query = """
        INSERT INTO expenses (user_id, amount, category, description, date)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (user_id, amount, category, description, date))
        conn.commit()
        print("Expense added successfully...........")

    def view_expenses(self):
        user_id = int(input("Enter user ID: "))

        query = """
        SELECT u.name, e.amount, e.category, e.description, e.date
        FROM users u
        JOIN expenses e ON u.user_id = e.user_id
        WHERE u.user_id = %s
        """
        cursor.execute(query, (user_id,))
        data = cursor.fetchall()

        if not data:
            print("No data found")
            return []

        print("\n--- Expenses ---")
        for row in data:
            print(row)

        return data


# FILTER DATA BY CATEGORY
def filter_by_category(data):
    category = input("Enter category: ").lower()
    result = list(filter(lambda x: x[2].lower() == category, data))

    print("\nFiltered:")
    for r in result:
        print(r)

# FILTER DATA BY DATE

def filter_by_date(data):
    date = input("Enter date (YYYY-MM-DD): ")
    result = [x for x in data if str(x[4]) == date]

    print("\nFiltered:")
    for r in result:
        print(r)


# TOTAL EXPENSES
def total_expense(data):
    amounts = list(map(lambda x: x[1], data))
    total = reduce(lambda a, b: a + b, amounts, 0)
    print("Total Expense:", total)


# CATEGORY WISE DATA
def category_wise(data):
    categories = {x[2] for x in data}
    result = {cat: sum([x[1] for x in data if x[2] == cat]) for cat in categories}

    for k, v in result.items():
        print(k, ":", v)


# HIGHEST EXPENSE
def highest_expense(data):
    highest = reduce(lambda x, y: x if x[1] > y[1] else y, data)
    print("Highest Expense: ", highest)


#  MONTHLY REPORT 
def monthly_report(data):
    report = {}
    for x in data:
        month = x[4].strftime("%Y-%m")
        report[month] = report.get(month, 0) + x[1]

    print("\nMonthly Report: ")
    for k, v in report.items():
        print(k, ":", v)


# SMART INSIGHT 
def smart_insight(data):
    categories = {x[2] for x in data}
    result = {cat: sum([x[1] for x in data if x[2] == cat]) for cat in categories}
    max_cat = max(result, key=result.get)

    print(f" You are spending too much on {max_cat}!")


# UPDATE EXPENSE
def update_expense():
    exp_id = int(input("Enter expense ID: "))
    amount = float(input("Enter new amount: "))

    query = "UPDATE expenses SET amount=%s WHERE exp_id=%s"
    cursor.execute(query, (amount, exp_id))
    conn.commit()
    print("Updated successfully!")


# DELETE EXPENSE
def delete_expense():
    exp_id = int(input("Enter expense ID: "))

    query = "DELETE FROM expenses WHERE exp_id=%s"
    cursor.execute(query, (exp_id,))
    conn.commit()
    print("Deleted successfully!")


# EXPENSE FUNCTION
exp = Expense("Sai")

while True:
    print("\n====== EXPENSE MANAGER ======")
    print("1---> Add User: \n2---> Add Expense:\n3---> View Expenses:\n4---> Filter by Category:\n5---> Filter by Date: \n6---> Total Expense:\n7---> Category-wise:\n8---> Highest Expense:\n9---> Monthly Report:\n10---> Smart Insight:\n11--->Update Expense: \n12---> Delete Expense:\n13---> Exit:")
    
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        user = User(name)
        user.add_user()

    elif choice == "2":
        exp.add_expense()

    elif choice == "3":
        data = exp.view_expenses()

    elif choice == "4":
        filter_by_category(data)

    elif choice == "5":
        filter_by_date(data)

    elif choice == "6":
        total_expense(data)

    elif choice == "7":
        category_wise(data)

    elif choice == "8":
        highest_expense(data)

    elif choice == "9":
        monthly_report(data)

    elif choice == "10":
        smart_insight(data)

    elif choice == "11":
        update_expense()

    elif choice == "12":
        delete_expense()

    elif choice == "13":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
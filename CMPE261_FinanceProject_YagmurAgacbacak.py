import csv
from datetime import datetime


class Transaction:
    def __init__(self, date, amount, t_type, category):
        self.date = date
        self.amount = amount
        self.type = t_type
        self.category = category

   # Displays the details of the transaction.
    def displayInfo(self):
        print(f"Date: {self.date}, Amount: {self.amount}, Type: {self.type}, Category: {self.category}")


class FinanceManager:
    def __init__(self):
        self.transactions = []

#Adds a new transaction to the system.
    def addTransaction(self, transaction):
        self.transactions.append(transaction)
        print("Transaction added successfully.")

#Generates a summary report of total income expenses, and savings.
    def generateReport(self):
        total_income = sum(t.amount for t in self.transactions if t.type == "income")
        total_expenses = sum(t.amount for t in self.transactions if t.type == "expense")
        total_savings = total_income - total_expenses
        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expenses: ${total_expenses:.2f}")
        print(f"Total Savings: ${total_savings:.2f}")

#Filters transactions by a given category.
    def filterByCategory(self, category):
        filtered = [t for t in self.transactions if t.category == category]
        if not filtered:
            print("No transactions found for this category.")
        else:
            for t in filtered:
                t.displayInfo()

#Saves all transactions to a file in a structured format.
    def saveToFile(self, filename):
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Amount", "Type", "Category"])
                for t in self.transactions:
                    writer.writerow([t.date, t.amount, t.type, t.category])
            print("Transactions saved to file successfully.")
        except Exception as e:
            print(f"Error saving to file: {e}")

#Loads transactions from a file.
    def loadFromFile(self, filename):
        try:
            with open(filename, mode='r') as file:
                reader = csv.DictReader(file)
                self.transactions = []
                for row in reader:
                    transaction = Transaction(row['Date'], float(row['Amount']), row['Type'], row['Category'])
                    self.transactions.append(transaction)
            print("Transactions loaded from file successfully.")
        except Exception as e:
            print(f"Error loading from file: {e}")

    def getTopExpenses(self, n):
        expenses = sorted([t for t in self.transactions if t.type == "expense"], key=lambda x: x.amount, reverse=True)
        for t in expenses[:n]:
            t.displayInfo()

    def getCategorySummary(self):
        summary = {}
        for t in self.transactions:
            if t.category not in summary:
                summary[t.category] = {"income": 0, "expense": 0}
            summary[t.category][t.type] += t.amount
        for category, amounts in summary.items():
            print(f"Category: {category}, Income: ${amounts['income']:.2f}, Expense: ${amounts['expense']:.2f}")


#Main Program
def main():
    fm = FinanceManager()
    while True:
        print("\nWelcome to the Personal Finance Management System.")
        print("1. Add Transaction")
        print("2. Generate Report")
        print("3. Filter by Category")
        print("4. Save to File")
        print("5. Load from File")
        print("6. Get Top Expenses")
        print("7. Get Category Summary")
        print("8. Exit")

        try:
            choice = int(input("Select an option: "))
            if choice == 1:
                print("Enter transaction details.")
                date = input("Date (YYYY-MM-DD): ")
                amount = float(input("Amount: "))
                t_type = input("Type (income/expense): ").lower()
                category = input("Category: ")
                fm.addTransaction(Transaction(date, amount, t_type, category))
            elif choice == 2:
                fm.generateReport()
            elif choice == 3:
                category = input("Enter category to filter: ")
                fm.filterByCategory(category)
            elif choice == 4:
                filename = input("Enter filename to save: ")
                fm.saveToFile(filename)
            elif choice == 5:
                filename = input("Enter filename to load: ")
                fm.loadFromFile(filename)
            elif choice == 6:
                n = int(input("Enter number of top expenses to retrieve: "))
                fm.getTopExpenses(n)
            elif choice == 7:
                fm.getCategorySummary()
            elif choice == 8:
                print("Exiting the system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError as e:
            print("Invalid input. Please enter a valid option.")


if __name__ == "__main__":
    main()

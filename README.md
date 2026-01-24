# 💰 Personal Finance Management System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Active-green)
![File System](https://img.shields.io/badge/Data-CSV-orange)

A command-line interface (CLI) application built with **Python** to help users track their income, expenses, and savings. This lightweight tool utilizes **Object-Oriented Programming (OOP)** principles and the standard `csv` library to persist financial data.

## 🚀 Features

* **Transaction Management:** Add income or expense records with details (Date, Amount, Category).
* **Financial Reports:** Generate summaries showing Total Income, Total Expenses, and Net Savings.
* **Data Persistence:** Save and load transactions using CSV files, ensuring data is never lost.
* **Analytics:**
    * **Category Filtering:** View transactions specific to a category (e.g., Food, Rent).
    * **Top Expenses:** Identify where the most money is being spent.
    * **Category Summary:** Detailed breakdown of income vs. expense per category.

## 🛠️ Code Structure

The application is structured around two main classes:

1.  **`Transaction`**: A model class representing individual financial records.
2.  **`FinanceManager`**: The controller class that handles logic, list operations, file I/O, and calculations.

## 📦 Installation & Usage

Since this project uses Python's standard libraries, no external installation (`pip install`) is required.

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/yourusername/finance-manager.git](https://github.com/yourusername/finance-manager.git)
    cd finance-manager
    ```

2.  **Run the Application**
    ```bash
    python main.py
    ```

3.  **Menu Options**
    Once the app starts, follow the on-screen prompts:
    ```text
    1. Add Transaction
    2. Generate Report
    3. Filter by Category
    4. Save to File (e.g., data.csv)
    5. Load from File
    6. Get Top Expenses
    7. Get Category Summary
    8. Exit
    ```

## 💾 Data Storage

The application saves data in a structured CSV format:
```csv
Date,Amount,Type,Category
2024-01-25,500.0,income,Freelance
2024-01-26,45.50,expense,Groceries

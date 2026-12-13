"""
Stock Portfolio Tracker
-----------------------

Concepts used: dictionary, input/output, basic arithmetic, file handling.
"""

import csv

# Hardcoded stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 200,
    "NVDA": 140,
}


def show_available_stocks():
    """Display all available stocks with their prices."""
    print("========== AVAILABLE STOCKS ==========")
    print("Stock        Price")
    print("------------------")
    for stock in STOCK_PRICES:
        price = STOCK_PRICES[stock]
        print(stock,price)


def get_quantity():
    """Keep asking until the user enters a valid whole number above 0."""
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                return quantity
            print("Quantity must be greater than 0.\n")
        except ValueError:
            print("Invalid input! Please enter a whole number.\n")


def show_summary(portfolio):
    """Print the portfolio summary table and return the total investment."""
    print("\n========== PORTFOLIO SUMMARY ==========\n")
    print(f"{'Stock':<13}{'Quantity':<13}{'Price':<13}{'Investment'}")
    print("-" * 55)

    total = 0
    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        investment = price * quantity
        total += investment
        print(f"{stock:<13}{quantity:<13}{price:<13}{investment}")

    print("-" * 55)
    print(f"TOTAL INVESTMENT: {total}")
    return total


def save_to_csv(portfolio, total, filename="portfolio.csv"):
    """Save the portfolio to a CSV file. Returns True if successful."""
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price", "Investment"])
            for stock, quantity in portfolio.items():
                price = STOCK_PRICES[stock]
                writer.writerow([stock, quantity, price, price * quantity])
            writer.writerow(["TOTAL INVESTMENT", "", "", total])
        return True
    except OSError:
        return False


def main():
    portfolio = {}

    print("===== STOCK PORTFOLIO TRACKER =====\n")
    show_available_stocks()

    while True:
        stock = input("\nEnter stock name: ").strip().upper()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print("Stock not found! Please choose from the available stocks.")
            continue

        quantity = get_quantity()
        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully!")
        print(f"Investment value: {STOCK_PRICES[stock] * quantity}")

    if not portfolio:
        print("\nNo stocks were entered. Goodbye!")
        return

    total = show_summary(portfolio)

    save = input("\nDo you want to save your portfolio? (yes/no): ").strip().lower()
    if save in ("yes", "y"):
        if save_to_csv(portfolio, total):
            print("\nPortfolio saved successfully in portfolio.csv!")
        else:
            print("\nSorry, the portfolio could not be saved.")

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
"""
CodeAlpha Internship - Task 2: Stock Portfolio Tracker
Goal: Build a simple stock tracker that calculates total investment
      based on manually defined stock prices.

Key Concepts Used: dictionary, input/output, basic arithmetic, file handling (optional)
"""

# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 145
}


def track_portfolio():
    portfolio = {}  # Will store stock_name -> quantity entered by the user

    print("=== Stock Portfolio Tracker ===")
    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price}")

    print("\nEnter stock name and quantity. Type 'done' as stock name to finish.\n")

    while True:
        stock_name = input("Enter stock name: ").upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print(f"'{stock_name}' not found in our price list. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity < 0:
                print("Quantity cannot be negative. Please try again.")
                continue
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")
            continue

        # Add to portfolio (combine if entered twice)
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        print(f"Added {quantity} share(s) of {stock_name}.\n")

    if not portfolio:
        print("No stocks were added. Exiting.")
        return

    # Calculate total investment
    total_investment = 0
    print("\n=== Portfolio Summary ===")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total_investment += value
        print(f"{stock}: {qty} share(s) x ${price} = ${value}")

    print(f"\nTotal Investment Value: ${total_investment}")

    # Optionally save the result to a file
    save_choice = input("\nSave this summary to a file? (yes/no): ").lower().strip()
    if save_choice == "yes":
        with open("portfolio_summary.txt", "w") as file:
            file.write("=== Portfolio Summary ===\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                file.write(f"{stock}: {qty} share(s) x ${price} = ${value}\n")
            file.write(f"\nTotal Investment Value: ${total_investment}\n")
        print("Summary saved to 'portfolio_summary.txt'.")


if __name__ == "__main__":
    track_portfolio()

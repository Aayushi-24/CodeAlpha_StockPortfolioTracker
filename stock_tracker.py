import csv
from pathlib import Path

# Fixed example prices in USD, not live market prices.
STOCK_PRICES = {'AAPL': 180, 'TSLA': 250, 'GOOGL': 140,
                'MSFT': 400, 'AMZN': 170}


def main():
    portfolio = {}
    print('Stock Portfolio Tracker (USD)')
    print('Available stocks (sample prices):')
    for symbol, price in STOCK_PRICES.items():
        print(f'{symbol}: ${price:.2f}')

    while True:
        symbol = input('\nEnter stock symbol (or done): ').strip().upper()
        if symbol == 'DONE':
            break
        if symbol not in STOCK_PRICES:
            print('Stock not available. Try again.')
            continue
        try:
            quantity = int(input('Enter quantity: '))
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print('Enter a positive whole number.')
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print('Stock added successfully!')

    if not portfolio:
        print('No stocks added.')
        return

    rows = []
    total = 0
    print('\n--- Portfolio Summary ---')
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        rows.append([symbol, quantity, price, value])
        print(f'{symbol}: {quantity} x ${price:.2f} = ${value:.2f}')
    print(f'Total investment value: ${total:.2f}')

    if input('Save to CSV? (y/n): ').strip().lower() in ('y', 'yes'):
        path = Path(__file__).resolve().parent / 'portfolio.csv'
        try:
            with path.open('w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Stock', 'Quantity', 'Price (USD)', 'Value (USD)'])
                writer.writerows(rows)
                writer.writerow(['TOTAL', '', '', total])
            print(f'Saved to {path}')
        except OSError as error:
            print(f'Could not save portfolio: {error}')


if __name__ == '__main__':
    main()

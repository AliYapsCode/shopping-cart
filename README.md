# Shopping Cart

A simple command-line shopping cart written in Python. You add items and their prices, and the program prints the item list and total when you finish.

## Requirements

- Python 3

## Run

```bash
python cart.py
```

## Usage

Enter an item name and its price, repeating for as many items as you like. Type `q` as the item name to finish.

```text
Enter the food item (or type 'q' to finish): apple
Enter the price for the apple: 2
Enter the food item (or type 'q' to finish): q
```

The program then lists every item in the cart and prints the total cost.

## Notes

Prices are read as whole numbers. Nothing is saved to disk; the cart exists only for that run.

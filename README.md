# UK Coin Weight Counter

A Python utility for calculating the value of UK coins based on their weight and automatically organizing them into standard bank bags.

## Features

- 🪙 **Weight-Based Counting**: Calculate coin values by weighing instead of manually counting
- 💰 **All UK Denominations**: Supports £2, £1, 50p, 20p, 10p, 5p, 2p, and 1p coins
- 🎒 **Automatic Bag Calculation**: Organizes coins into standard bank bags with proper limits
- ⚠️ **Weight Validation**: Warns when measured weights don't match expected values
- 🎨 **Color-Coded Output**: Easy-to-read terminal display with colorama
- 📊 **Summary Reports**: Get a complete summary of all counted coins and total value

## Requirements

- Python 3.6 or higher
- colorama (optional, for colored output)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/davesamwell/uk_coin_weight_counter.git
cd uk_coin_weight_counter
```

2. (Optional) Set up a virtual environment and install dependencies:
```bash
source setup_venv.sh
```

Or manually:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Simply run the script and follow the prompts:

```bash
python3 coins.py
```

The script will:
1. Ask you to weigh each coin denomination in grams
2. Calculate the number of coins and their total value
3. Warn you if weights don't match expected values
4. Organize coins into standard bank bags
5. Provide a complete summary with totals

### Example Session

```
==================================================================
                    UK COIN COUNTER BY WEIGHT                    
==================================================================

Weigh your coins and enter the weight in grams for each denomination.

£2 Coins (Weight: 12.0g each)
-------------------------------
Enter weight for £2 coins (grams, or 0 to skip): 120
Number of coins: 10
Total value: £20.00
Expected weight: 120.00g (actual: 120.00g)
Bags needed: 1
  Bag 1: £20.00 (10 coins, 120.00g)

£1 Coins (Weight: 8.75g each)
-------------------------------
Enter weight for £1 coins (grams, or 0 to skip): 87.5
Number of coins: 10
Total value: £10.00
Expected weight: 87.50g (actual: 87.50g)
Bags needed: 1
  Bag 1: £10.00 (10 coins, 87.50g)
```

## Bank Bag Limits

The script uses standard UK bank bag limits:

| Coin | Bag Value | Coins per Full Bag |
|------|-----------|-------------------|
| £2   | £20       | 10                |
| £1   | £20       | 20                |
| 50p  | £10       | 20                |
| 20p  | £10       | 50                |
| 10p  | £5        | 50                |
| 5p   | £5        | 100               |
| 2p   | £1        | 50                |
| 1p   | £1        | 100               |

## Coin Specifications

Official UK coin weights used by the script:

| Coin | Weight   |
|------|----------|
| £2   | 12.00g   |
| £1   | 8.75g    |
| 50p  | 8.00g    |
| 20p  | 5.00g    |
| 10p  | 6.50g    |
| 5p   | 3.25g    |
| 2p   | 7.12g    |
| 1p   | 3.56g    |

## Tips for Accurate Weighing

- Use a digital scale accurate to at least 0.1g
- Weigh coins on a flat, stable surface
- Zero/tare your scale before each measurement
- The script warns if measured weight differs by more than 2g or 2%
- Consider weighing coins in smaller batches if you have many

## License

MIT License - feel free to use and modify as needed.

## Author

Dave Samwell

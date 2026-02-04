#!/usr/bin/env python3
"""
UK Coin Counter by Weight
Calculates the value of UK coins based on their weight and organizes them into bank bags.
"""

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False
    # Fallback to no colors
    class Fore:
        GREEN = CYAN = YELLOW = RED = MAGENTA = BLUE = WHITE = ""
    class Style:
        BRIGHT = RESET_ALL = ""

# Coin data: (weight_in_grams, value_in_pence, bag_limit_in_pence, name)
COINS = [
    (12.0, 200, 2000, "£2"),
    (8.75, 100, 2000, "£1"),
    (8.0, 50, 1000, "50p"),
    (5.0, 20, 1000, "20p"),
    (6.5, 10, 500, "10p"),
    (3.25, 5, 500, "5p"),
    (7.12, 2, 100, "2p"),
    (3.56, 1, 100, "1p"),
]

# Rounding threshold for warnings
WEIGHT_DIFFERENCE_THRESHOLD_GRAMS = 2.0  # Warn if weight is off by more than 2g
WEIGHT_DIFFERENCE_THRESHOLD_PERCENT = 2.0  # Or more than 2% of total weight


def format_money(pence):
    """Format pence as pounds and pence."""
    pounds = pence / 100
    return f"£{pounds:.2f}"


def print_header():
    """Print the script header."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'UK COIN COUNTER BY WEIGHT':^70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}{Style.RESET_ALL}\n")


def print_section_header(text):
    """Print a section header."""
    print(f"\n{Fore.MAGENTA}{Style.BRIGHT}{text}")
    print(f"{Fore.MAGENTA}{'-'*len(text)}{Style.RESET_ALL}")


def get_weight_input(coin_name):
    """Get weight input from user with validation."""
    while True:
        try:
            weight_input = input(f"{Fore.YELLOW}Enter weight for {Style.BRIGHT}{coin_name}{Style.RESET_ALL}{Fore.YELLOW} coins (grams, or 0 to skip): {Style.RESET_ALL}")
            weight = float(weight_input)
            if weight < 0:
                print(f"{Fore.RED}Please enter a non-negative number.{Style.RESET_ALL}")
                continue
            return weight
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a number.{Style.RESET_ALL}")
        except KeyboardInterrupt:
            print(f"\n{Fore.RED}Operation cancelled by user.{Style.RESET_ALL}")
            exit(0)


def calculate_bags(total_value, bag_limit):
    """Calculate number of bags needed and value per bag."""
    if total_value == 0:
        return 0, []
    
    num_full_bags = total_value // bag_limit
    remaining_value = total_value % bag_limit
    
    bags = [bag_limit] * num_full_bags
    if remaining_value > 0:
        bags.append(remaining_value)
    
    return len(bags), bags


def main():
    print_header()
    
    print(f"{Fore.WHITE}Weigh your coins and enter the weight in grams for each denomination.")
    print(f"The script will calculate the value and organize them into bank bags.{Style.RESET_ALL}\n")
    
    results = []
    grand_total = 0
    
    # Process each coin denomination
    for coin_weight, coin_value, bag_limit, coin_name in COINS:
        print_section_header(f"{coin_name} Coins (Weight: {coin_weight}g each)")
        
        weight = get_weight_input(coin_name)
        
        if weight == 0:
            print(f"{Fore.WHITE}Skipped.{Style.RESET_ALL}\n")
            continue
        
        # Calculate number of coins
        exact_coins = weight / coin_weight
        num_coins = round(exact_coins)
        
        # Calculate values
        total_value = num_coins * coin_value
        expected_weight = num_coins * coin_weight
        weight_difference = abs(weight - expected_weight)
        weight_diff_percentage = (weight_difference / weight * 100) if weight > 0 else 0
        
        # Display results
        print(f"{Fore.GREEN}Number of coins: {Style.BRIGHT}{num_coins}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Total value: {Style.BRIGHT}{format_money(total_value)}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Expected weight: {expected_weight:.2f}g (actual: {weight:.2f}g){Style.RESET_ALL}")
        
        # Warning for significant weight difference
        has_rounding_warning = False
        if weight_difference > WEIGHT_DIFFERENCE_THRESHOLD_GRAMS and weight_diff_percentage > WEIGHT_DIFFERENCE_THRESHOLD_PERCENT:
            has_rounding_warning = True
            print(f"{Fore.RED}{Style.BRIGHT}⚠ WARNING: Weight mismatch! Off by {weight_difference:.1f}g ({weight_diff_percentage:.1f}%){Style.RESET_ALL}")
            print(f"{Fore.RED}Expected {expected_weight:.2f}g for {num_coins} coins. Please verify your weighing.{Style.RESET_ALL}")
        
        # Calculate bags
        num_bags, bag_values = calculate_bags(total_value, bag_limit)
        
        if num_bags > 0:
            if num_bags > 1:
                print(f"{Fore.RED}{Style.BRIGHT}⚠ WARNING: Multiple bags required!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Bags needed: {Style.BRIGHT}{num_bags}{Style.RESET_ALL}")
            for i, bag_value in enumerate(bag_values, 1):
                coins_in_bag = bag_value // coin_value
                bag_weight = coins_in_bag * coin_weight
                print(f"{Fore.CYAN}  Bag {i}: {format_money(bag_value)} ({coins_in_bag} coins, {bag_weight:.2f}g){Style.RESET_ALL}")
        
        print()
        
        # Store results for summary
        results.append({
            'name': coin_name,
            'num_coins': num_coins,
            'total_value': total_value,
            'num_bags': num_bags,
            'rounding_warning': has_rounding_warning
        })
        
        grand_total += total_value
    
    # Ask for notes
    print_section_header("Bank Notes")
    notes_value = 0
    while True:
        try:
            notes_input = input(f"{Fore.YELLOW}Enter total value of notes (£, or 0 to skip): {Style.RESET_ALL}£")
            notes_pounds = float(notes_input)
            if notes_pounds < 0:
                print(f"{Fore.RED}Please enter a non-negative number.{Style.RESET_ALL}")
                continue
            notes_value = int(notes_pounds * 100)  # Convert to pence
            if notes_value > 0:
                print(f"{Fore.GREEN}Notes value: {Style.BRIGHT}{format_money(notes_value)}{Style.RESET_ALL}\n")
            else:
                print(f"{Fore.WHITE}No notes added.{Style.RESET_ALL}\n")
            break
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a number.{Style.RESET_ALL}")
        except KeyboardInterrupt:
            print(f"\n{Fore.RED}Operation cancelled by user.{Style.RESET_ALL}")
            exit(0)
    
    grand_total += notes_value
    
    # Print summary
    if results or notes_value > 0:
        print_section_header("SUMMARY")
        print()
        
        print(f"{Fore.WHITE}{Style.BRIGHT}{'Denomination':<15} {'Coins':<10} {'Value':<12} {'Bags':<8}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{'-'*45}{Style.RESET_ALL}")
        
        for result in results:
            warnings = ""
            if result['rounding_warning']:
                warnings += f"{Fore.RED} ⚠ Rounding{Style.RESET_ALL}"
            if result['num_bags'] > 1:
                warnings += f"{Fore.RED} ⚠ {result['num_bags']} bags{Style.RESET_ALL}"
            print(f"{Fore.WHITE}{result['name']:<15} {result['num_coins']:<10} {format_money(result['total_value']):<12} {result['num_bags']:<8}{warnings}{Style.RESET_ALL}")
        
        print(f"{Fore.WHITE}{'-'*45}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{Style.BRIGHT}TOTAL: {format_money(grand_total)}{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    else:
        print(f"{Fore.YELLOW}No coins were counted.{Style.RESET_ALL}\n")


if __name__ == "__main__":
    main()

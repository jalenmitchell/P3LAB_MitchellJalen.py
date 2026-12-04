# Jalen Mitchell
# December 4, 2026
# P3LAB
# This program calculates the fewest bills and coins for an amount.

# Pseudocode:
# Ask the user for an amount of money.
# Convert the amount to whole cents.
# Calculate each denomination using floor division.
# Subtract the value of each denomination from the remaining cents.
# Display only nonzero denominations using singular or plural names.

amount = float(input('Enter the amount of money as a float: $'))
cents = int(round(amount * 100))

dollars = cents // 100
cents = cents - dollars * 100
quarters = cents // 25
cents = cents - quarters * 25
dimes = cents // 10
cents = cents - dimes * 10
nickels = cents // 5
cents = cents - nickels * 5
pennies = cents

if amount == 0:
    print('No change')

if dollars == 1:
    print('1 Dollar')
elif dollars > 1:
    print(dollars, 'Dollars')

if quarters == 1:
    print('1 Quarter')
elif quarters > 1:
    print(quarters, 'Quarters')

if dimes == 1:
    print('1 Dime')
elif dimes > 1:
    print(dimes, 'Dimes')

if nickels == 1:
    print('1 Nickel')
elif nickels > 1:
    print(nickels, 'Nickels')

if pennies == 1:
    print('1 Penny')
elif pennies > 1:
    print(pennies, 'Pennies')

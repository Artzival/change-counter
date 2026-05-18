from decimal import Decimal, ROUND_HALF_UP

amount_owed = Decimal(input("Enter the amount owed: $")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
payment = Decimal(input("Enter the payment amount: $")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
change_total = payment - amount_owed
print("Change owed: $" + str(change_total))
change_dollars = change_total // Decimal("1.00")
change_total = change_total - change_dollars
change_quarters = change_total // Decimal("0.25")
change_total = change_total - (change_quarters * Decimal("0.25"))
change_dimes = change_total // Decimal("0.10")
change_total = change_total - (change_dimes * Decimal("0.10"))
change_nickels = change_total // Decimal("0.05")
change_total = change_total - (change_nickels * Decimal("0.05"))
change_pennies = change_total // Decimal("0.01")
print(f"Change owed: {change_dollars} dollar(s), {change_quarters} quarter(s), {change_dimes} dime(s), {change_nickels} nickel(s), {change_pennies} penny(ies)")

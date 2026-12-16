total = int(input("Enter the total purchase amount (rubles): "))
paid = int(input("Enter the amount paid to the cashier (rubles): "))

change = paid - total

banknotes_100 = change // 100
remaining_rubles = change % 100

print(f"Your change is: {change} rubles.")
print(f"100-ruble banknotes: {banknotes_100}, remaining rubles: {remaining_rubles}")
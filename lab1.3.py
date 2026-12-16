price1 = float(input("Enter the price of the first item: "))
price2 = float(input("Enter the price of the second item: "))
price3 = float(input("Enter the price of the third item: "))

total_sum = price1 + price2 + price3
average_check = total_sum / 3

print(f"Total purchase amount: {total_sum:.2f}")
print(f"Average check: {average_check:.2f}")
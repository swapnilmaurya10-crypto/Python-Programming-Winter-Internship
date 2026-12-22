# Program 1: Multiplication Table Generator
# Takes any number from the user and prints its table from 1 to 10 using a for loop.

while True:
    try:
        num = float(input("Enter a number: "))
        break
    except ValueError:
        print("Please enter a valid number.")

# Display whole numbers cleanly without '.0'
display_num = int(num) if num.is_integer() else num

print(f"\nMultiplication Table of {display_num}")
print("-" * 26)

for i in range(1, 11):
    result = num * i
    display_res = int(result) if result.is_integer() else round(result, 4)
    print(f"{display_num} x {i:2d} = {display_res}")

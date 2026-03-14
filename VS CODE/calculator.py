
num1 = int(input("first number:  "))
num2 = int(input("second number:  "))

print("Select operation. \n")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")  

choice = input("Chose operation [1/2/3/4]:  ")
if choice == '1':
    print(num1 + num2)
elif choice == '2':
    print(num1 - num2)
elif choice == '3':
    print(num1 * num2)
elif choice == '4':
    if num2 == 0:
        print(num1 / num2)
    else:
        print("Division by zero!")
else:
    print("Invalid input!")
     

   


try:
    print("------------------ Simple Calculator ------------------")
    num_1 = int(input("Enter First Number : "))
    num_2 = int(input("Enter Second Number : "))

    print("\nChoice to calculate to Perform \n")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")

    cal = input("Enter Your Choice (name or number): ").strip().lower()

    if cal == "addition" or cal == "1":
        ans = num_1 + num_2
    elif cal == "subtraction" or cal == "2":
        ans = num_1 - num_2
    elif cal == "multiplication" or cal == "3":
        ans = num_1 * num_2
    elif cal == "division" or cal == "4":
        if num_2 == 0:
            print("Error: Can't Divide By Zero.")
            ans = None
        else:
            ans = num_1 / num_2
    elif cal == "modulus" or cal == "5":
        if num_2 == 0:
            print("Error: Can't Divide By Zero.")
            ans = None
        else:
            ans = num_1 % num_2
    else:
        print("Invalid Operation")
        ans = None
    
    if ans is not None:
        print(f"The Answer Is : {ans}")
except ValueError:
    print(" ❌ Invalid Input. Please Enter valid Number")
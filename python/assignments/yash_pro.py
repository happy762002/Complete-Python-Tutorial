while (True):
    print("*"*44)
    print("="*10, "Number Operations Menu", "="*10)
    print("*"*44)
    print("1) Find the Even Number.\n" 
          "2) Find the Odd Number.\n" 
          "3) Find the Prime Number.\n" 
          "4) Find the Sum of N Numbers.\n" 
          "5) Find the Factorial.\n"
          "6) Exit")
    print("*"*44)

    choice = int(input("Enter your choice: "))
    

    if (choice == 1):
        n = int(input("Enter the number till range: "))
        evn = [i for i in range(1, n+1) if i % 2 == 0]
        print(f"\n======== The List of Even Numbers within the range from 1-{n} are ========\n")
        print(evn)

    elif (choice == 2):
        n = int(input("Enter the number till range: "))
        odd = [i for i in range(1, n+1) if i % 2 != 0]
        print(f"\n======== The List of Odd Numbers within the range from 1-{n} are ========\n")
        print(odd)

    elif (choice == 3):
        n = int(input("Enter the number till range: "))
        prime = []
        for i in range(2, n+1):
            for j in range(2, i):
                if i % j == 0:
                    break
            else:
                prime.append(i)
        print(f"\n======== The List of Prime Numbers within the range from 1-{n} are ========\n")
        print(prime)

    elif (choice == 4):
        n = int(input("Enter the number till range: "))
        numbers = [i for i in range(1, n+1)]
        total = 0
        [total := total + i for i in numbers]
        print(f"\n======== The List of Sum of N Numbers within the range from 1-{n} are ========\n")
        print(f"{numbers} = {total}")

    elif (choice == 5):
        n = int(input("Enter the number till range: "))
        numbers = [i for i in range(1, n+1)]
        fac = 1
        [fac := fac * i for i in numbers]
        print(f"\n======== The List of Factorial of Numbers within the range from 1-{n} are ========\n")
        print(f"{numbers} = {fac}")

    elif (choice == 6):
        print("Exiting the program...... Goodbye!")
        break

    else:
        print("Invalid input. Please try again.")

    print("\n")
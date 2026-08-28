while True:
    finalbill = 0
    per_person = 0

    try:
        price = int(input("Enter the price: "))
        discount_percent = int(input("Enter the discount percentage: "))
        humans = int(input("Enter the amount of humans paying: "))

        if price < 0 or discount_percent < 0 or humans <= 0:
            raise ValueError

        discount_amount = discount_percent * price / 100
        finalbill = price - discount_amount
        per_person = finalbill / humans

        print("Thanks for coming and giving me your money")
        print(f"You paid {per_person} and the total was {finalbill}")

    except ValueError:
        print("Don't be a bad boy and try to cheat the system, 0s are not allowed!")
    except ZeroDivisionError:
        print("Unless the humans species is extinct there is more than 0 humans")
    except SyntaxError:
        print("Contact someone immediately, the system is internally exploding")

    again = input("Are you a new person? (yes/no): ")
    if again != "yes":
        break
